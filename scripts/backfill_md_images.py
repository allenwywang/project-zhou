#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
存量 Markdown 补图（图文对齐回填）

给**已有**的知识库 Markdown 补上 PDF 内嵌图，并按图在 PDF 原文中的位置
插入对应段落之后——不改写正文文字，只插入图片引用与落盘图片。

用途（2026-12-31）：JM 通道在补能力之前完全丢弃 PDF 内嵌图，导致
含图 PDF 转成 MD 后图文俱失。存量 MD 已经转换完毕、无法重跑（会覆盖），
本脚本做增量回填。

安全约束：
  - **不改正文文字**：只在段落之间插入 `![](...)` 引用行；
  - 幂等：已有图片引用的文件直接跳过；
  - 不覆盖已有 MD（先写临时文件再原子替换）；
  - 逐个文件失败互不影响，失败只报告不阻断。

用法：
  env -u PYTHONPATH /usr/bin/python3 scripts/backfill_md_images.py \
      --pdf <PDF> --md <MD>
  env -u PYTHONPATH /usr/bin/python3 scripts/backfill_md_images.py \
      --kb <知识库JM系列目录> --archive <存档库根>
"""

import argparse
import os
import re
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from pdf_aligned_md import build_aligned_markdown  # noqa: E402

IMG_LINE = re.compile(r"^!\[[^\]]*\]\(([^)]+)\)")


def md_has_images(md_path: Path) -> bool:
    try:
        for line in md_path.read_text(encoding="utf-8").splitlines():
            if IMG_LINE.match(line.strip()):
                return True
    except Exception:
        return False
    return False


def backfill(pdf_path: Path, md_path: Path, force: bool = False,
             rebuild: bool = False) -> tuple[bool, str]:
    """给单个 MD 回填图文对齐的图片。返回 (是否改动, 说明)。

    force:   已有图片引用时也继续（会追加，可能重复）
    rebuild: 先剥离现有图片引用行再重建——用于修正**图序/锚点错乱**的情况
             （图都在但位置不对，例如同一锚点文本在全文重复导致图序颠倒）
    """
    if not pdf_path.exists():
        return False, "PDF 不存在: %s" % pdf_path
    if not md_path.exists():
        return False, "MD 不存在: %s" % md_path
    if not force and not rebuild and md_has_images(md_path):
        return False, "已有图片引用，跳过"

    original = md_path.read_text(encoding="utf-8")
    lines = original.split("\n")
    if rebuild:
        # 剥离既有图片引用行（及其相邻空行），只留正文内容参与重建
        stripped = [l for l in lines if not IMG_LINE.match(l.strip())]
        # 连续空行压成一个，避免剥离后留下三连空行
        body_lines = []
        for l in stripped:
            if not l.strip():
                if body_lines and not body_lines[-1].strip():
                    continue
                body_lines.append("")
            else:
                body_lines.append(l)
        while body_lines and not body_lines[0].strip():
            body_lines.pop(0)
        while body_lines and not body_lines[-1].strip():
            body_lines.pop()
        lines = body_lines
    body = [l for l in lines if l.strip()]
    if not body:
        return False, "MD 为空"

    # 临时文件做落点，避免中途失败污染知识库
    tmp_dir = Path(tempfile.mkdtemp(prefix="mdimg_"))
    tmp_md = tmp_dir / md_path.name
    try:
        aligned, names = build_aligned_markdown(pdf_path, tmp_md, md_path.stem, body)
        if not names:
            return False, "PDF 无可用图片"
        # build_aligned_markdown 把图片落到了 tmp_md.parent/_assets/，
        # 需迁到 MD 真实位置的同级 _assets/
        real_assets = md_path.parent / "_assets"
        real_assets.mkdir(parents=True, exist_ok=True)
        moved = []
        for n in names:
            src = tmp_md.parent / "_assets" / n
            if src.exists():
                dst = real_assets / n
                if not dst.exists():
                    os.replace(str(src), str(dst))
                moved.append(n)
        new_text = "\n".join(aligned)
        if new_text.rstrip() == original.rstrip():
            return False, "对齐后内容无变化"
        # 原子替换
        fd, tmp_out = tempfile.mkstemp(dir=str(md_path.parent), suffix=".md.tmp")
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(new_text)
        os.replace(tmp_out, str(md_path))
        return True, "补图 %d 张 -> %s" % (len(moved), real_assets.name)
    finally:
        try:
            import shutil
            shutil.rmtree(tmp_dir, ignore_errors=True)
        except Exception:
            pass


def main() -> int:
    ap = argparse.ArgumentParser(description="存量 Markdown 图文对齐回填")
    ap.add_argument("--pdf", type=Path, help="源 PDF 路径")
    ap.add_argument("--md", type=Path, help="目标 Markdown 路径")
    ap.add_argument("--kb", type=Path, help="知识库 JM 系列目录（递归扫描）")
    ap.add_argument("--archive", type=Path, help="存档库根（按文件名匹配 PDF）")
    ap.add_argument("--force", action="store_true", help="已有图片也重新回填")
    ap.add_argument("--rebuild", action="store_true",
                    help="重建图文对齐：先剥离现有图片引用行再按原文位置重建"
                         "（用于修正图序/锚点错乱；不改正文文字）")
    args = ap.parse_args()

    jobs = []
    if args.pdf and args.md:
        jobs.append((args.pdf, args.md))
    elif args.kb and args.archive:
        # 按文件名在存档库里找同名 PDF
        pdf_index = {}
        for dp, _dirs, fs in os.walk(args.archive):
            for f in fs:
                if f.lower().endswith(".pdf"):
                    pdf_index.setdefault(f, []).append(Path(dp) / f)
        for dp, _dirs, fs in os.walk(args.kb):
            for f in fs:
                if not f.endswith(".md"):
                    continue
                md = Path(dp) / f
                cands = pdf_index.get(f[:-3] + ".pdf", [])
                if cands:
                    jobs.append((cands[0], md))
    else:
        ap.error("需要 --pdf/--md 或 --kb/--archive")

    n_ok = n_skip = n_fail = 0
    for pdf, md in jobs:
        try:
            changed, msg = backfill(pdf, md, force=args.force, rebuild=args.rebuild)
            if changed:
                n_ok += 1
                print("[OK] %s：%s" % (md.name, msg))
            else:
                n_skip += 1
                print("[SKIP] %s：%s" % (md.name, msg))
        except Exception as e:
            n_fail += 1
            print("[FAIL] %s：%s: %s" % (md.name, type(e).__name__, e))
    print("\n合计：回填 %d，跳过 %d，失败 %d" % (n_ok, n_skip, n_fail))
    return 0 if n_fail == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
