#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""副教主系列（python + 外篇）知识库覆盖度核对。

对照两边的「源件编号」与「知识库篇目编号」，列出缺口：

- 源侧：项目资料库 `周老师茶馆历史文档/Python学习材料/` 下的单篇 PDF
  （Python学习材料NNN / ptyhon学习材料NNN / 外篇NNN / WPNNN），
  以及合订卷（如 Python学习材料22-32.pdf）内部按标题行拆出的篇目；
- 库侧：知识库 `茶馆杂谈/系列/副教主倒灶/` 下的
  `YYYY-MM-DD_副教主倒灶（NNN）.md` 与 `YYYY-MM-DD_外篇NNN.md`。

用法（AI 会话内需清 PYTHONPATH）：
    env -u PYTHONPATH /usr/bin/python3 scripts/series_coverage_check.py
退出码：0 无缺口；1 存在缺口；2 输入不可用。
"""
import os
import re
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).parent.parent
ARCHIVE_DIR = PROJECT_ROOT / "周老师茶馆历史文档" / "Python学习材料"
KB_DIR = (PROJECT_ROOT.parent / "历史学习资料" / "历史学习" / "raw" / "articles"
          / "茶馆杂谈" / "系列" / "副教主倒灶")

PY_NAME = re.compile(r"^(?:[Pp]ython学习材料|ptyhon学习材料)(\d+)$")
WP_NAME = re.compile(r"^(?:外篇|WP)\s*(\d+)$")
PY_INNER = re.compile(r"^副教主倒灶（(\d+)）\s*$")


def inner_pieces(pdf_path: Path) -> set:
    """合订卷内部按标题行切出的 python 篇目编号。"""
    try:
        import fitz
    except ImportError:
        return set()
    out = set()
    try:
        doc = fitz.open(str(pdf_path))
    except Exception:
        return out
    for page in doc:
        for line in (page.get_text() or "").splitlines():
            m = PY_INNER.match(line.strip())
            if m:
                out.add(int(m.group(1)))
    doc.close()
    return out


def collect_sources() -> tuple:
    py, wp, unknown = set(), set(), []
    if not ARCHIVE_DIR.is_dir():
        return set(), set(), ["资料库目录不存在：%s" % ARCHIVE_DIR]
    for pdf in sorted(ARCHIVE_DIR.glob("*.pdf")):
        stem = pdf.stem.strip()
        m = PY_NAME.match(stem)
        if m:
            py.add(int(m.group(1)))
            continue
        m = WP_NAME.match(stem)
        if m:
            wp.add(int(m.group(1)))
            continue
        pieces = inner_pieces(pdf)
        if pieces:
            py |= pieces
        else:
            unknown.append(stem)
    return py, wp, unknown


def collect_kb() -> tuple:
    py, wp = set(), set()
    if not KB_DIR.is_dir():
        return set(), set()
    for md in KB_DIR.rglob("*.md"):
        m = re.search(r"副教主倒灶（(\d+)）", md.name)
        if m:
            py.add(int(m.group(1)))
            continue
        m = re.search(r"外篇\s*(\d+)", md.name)
        if m:
            wp.add(int(m.group(1)))
    return py, wp


def main() -> int:
    src_py, src_wp, unknown = collect_sources()
    kb_py, kb_wp = collect_kb()
    if not src_py and not src_wp:
        print("[FAIL] 源侧没有读到任何系列篇目（资料库路径可能不对）")
        return 2
    miss_py = sorted(src_py - kb_py)
    miss_wp = sorted(src_wp - kb_wp)
    print("源侧：python %d 篇、外篇 %d 篇" % (len(src_py), len(src_wp)))
    print("库侧：python %d 篇、外篇 %d 篇" % (len(kb_py), len(kb_wp)))
    if unknown:
        print("[WARN] 无法归类的源文件 %d 个：%s" % (len(unknown), "、".join(unknown[:5])))
    if miss_py:
        print("[FAIL] 缺 python 篇目 %d 个：%s" % (len(miss_py), miss_py))
    if miss_wp:
        print("[FAIL] 缺外篇篇目 %d 个：%s" % (len(miss_wp), miss_wp))
    if miss_py or miss_wp:
        print("补齐方式：python3 scripts/series_to_md.py --series all --incremental")
        return 1
    print("[OK] 副教主系列（python + 外篇）知识库覆盖完整，无缺口")
    return 0


if __name__ == "__main__":
    sys.exit(main())
