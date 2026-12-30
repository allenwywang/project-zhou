#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""知识库 frontmatter 回填与校验（入库不留白）。

背景（2026-12-30）：`pdf_to_md.py` 转出的 JM Markdown **不带 frontmatter**，
新增文章落库后 `title/author/jm_number/date/date_confidence/source/date_note`
全缺，直到人工在知识库侧跑 `ops/scripts/jm_frontmatter_dates.py` 才补上，
于是出现「入库即漏填」。本脚本把这一步收进同步链：

1. `--apply`：调用知识库侧 `ops/scripts/jm_frontmatter_dates.py --apply`
   （按蓝奏云目录登记日 + PDF 定稿日推算写作日期，缺失的 JM 才写，已有的不动）。
2. 校验：扫描知识库 `JM系列/`、`公众号直采/`、`系列/` 全部 Markdown，
   缺 frontmatter 或缺关键字段一律列出；缺整块 frontmatter 判 FAIL。

用法：
  env -u PYTHONPATH /usr/bin/python3 scripts/backfill_frontmatter.py --apply
  env -u PYTHONPATH /usr/bin/python3 scripts/backfill_frontmatter.py --check

退出码：0 全部合规；1 有缺失（FAIL）；2 知识库目录不可用。
"""
import argparse
import os
import re
import subprocess
import sys
from pathlib import Path

KB_ROOT = Path(os.environ.get(
    "KB_ROOT", "/Users/allenwywang/allen个人项目/历史学习资料/历史学习"))
KB_ARTICLES = KB_ROOT / "raw/articles/茶馆杂谈"
KB_DATE_SCRIPT = KB_ROOT / "ops/scripts/jm_frontmatter_dates.py"

# 各管线必需的 frontmatter 键。缺失整块 = FAIL；缺其中任一 = WARN。
REQUIRED = {
    "JM系列": ("title", "date", "jm_number"),
    "公众号直采": ("title", "date", "source"),
    "系列": ("title", "date"),
}
# 允许的替代键：老文章用 source_note / real_title 等人工字段代替。
ALIASES = {
    "source": ("source_note",),
    "title": ("real_title",),
    "author": (),
    "account": (),
    "date": (),
    "jm_number": (),
}


def read_frontmatter(path: Path):
    """返回 (keys, has_block)。has_block=False 表示文件根本没有 frontmatter。"""
    try:
        head = path.open(encoding="utf-8", errors="ignore").read(4000)
    except OSError:
        return set(), False
    if not head.startswith("---\n"):
        return set(), False
    end = head.find("\n---", 3)
    if end < 0:
        return set(), False
    keys = set()
    for line in head[3:end].splitlines():
        m = re.match(r"^([A-Za-z_][A-Za-z0-9_]*)\s*:", line)
        if m:
            keys.add(m.group(1))
    return keys, True


def apply_kb_dates(verbose=True):
    """调用知识库侧日期脚本回填 JM frontmatter（脚本缺失则跳过并提示）。"""
    if not KB_DATE_SCRIPT.exists():
        print("[WARN] 找不到 %s，跳过 JM 日期回填" % KB_DATE_SCRIPT)
        return 0
    env = dict(os.environ)
    env.pop("PYTHONPATH", None)
    cmd = ["/usr/bin/python3", str(KB_DATE_SCRIPT), "--apply"]
    print("=== 回填 JM frontmatter（知识库侧日期脚本） ===")
    proc = subprocess.run(cmd, env=env, cwd=str(KB_ROOT))
    rc = proc.returncode
    if rc != 0:
        print("[FAIL] 日期脚本退出码 %d" % rc)
    return rc


def scan():
    fail = []   # 整块 frontmatter 缺失
    warn = []   # 缺关键字段
    counts = {}
    for sub, required in REQUIRED.items():
        base = KB_ARTICLES / sub
        if not base.is_dir():
            continue
        n_md = 0
        for dp, _dirs, files in os.walk(base):
            for fn in files:
                if not fn.endswith(".md"):
                    continue
                p = Path(dp) / fn
                n_md += 1
                keys, has_block = read_frontmatter(p)
                if not has_block:
                    fail.append((sub, str(p.relative_to(KB_ARTICLES)), "无 frontmatter"))
                    continue
                missing = []
                for k in required:
                    if k in keys:
                        continue
                    if any(a in keys for a in ALIASES.get(k, ())):
                        continue
                    missing.append(k)
                if missing:
                    warn.append((sub, str(p.relative_to(KB_ARTICLES)),
                                 "缺字段 " + ",".join(missing)))
        counts[sub] = n_md
    return counts, fail, warn


def main():
    ap = argparse.ArgumentParser(description="知识库 frontmatter 回填与校验")
    ap.add_argument("--apply", action="store_true", help="先回填 JM 日期/frontmatter 再校验")
    ap.add_argument("--check", action="store_true", help="只校验（默认行为）")
    ap.add_argument("--limit", type=int, default=20, help="每类最多列出多少条")
    args = ap.parse_args()

    if not KB_ARTICLES.is_dir():
        print("[FAIL] 知识库目录不存在：%s" % KB_ARTICLES)
        return 2

    if args.apply and not args.check:
        rc = apply_kb_dates()
        if rc != 0:
            return rc

    counts, fail, warn = scan()
    print()
    print("=== 知识库 frontmatter 校验 ===")
    for sub, n in sorted(counts.items()):
        print("  %-8s %d 个 md" % (sub, n))
    if fail:
        print("[FAIL] %d 个 md 完全没有 frontmatter：" % len(fail))
        for sub, rel, why in fail[: args.limit]:
            print("    - %s（%s）" % (rel, why))
        if len(fail) > args.limit:
            print("    ... 其余 %d 条略" % (len(fail) - args.limit))
    if warn:
        print("[WARN] %d 个 md 缺关键字段：" % len(warn))
        for sub, rel, why in warn[: args.limit]:
            print("    - %s（%s）" % (rel, why))
        if len(warn) > args.limit:
            print("    ... 其余 %d 条略" % (len(warn) - args.limit))
    if not fail and not warn:
        print("[OK] 全部 md 均含 frontmatter 且关键字段齐全")
    return 1 if fail else 0


if __name__ == "__main__":
    sys.exit(main())
