#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""系列管线的一键增量更新。

适用场景：同步脚本把新文章 PDF 放进资料库后，跑一次本脚本即可完成
「刷新日期 → 转 Markdown → 反刷 PDF → 重建书稿/EPUB → 刷新清单」。

用法：
    cd scripts
    python3 series_update.py              # 增量（默认）
    python3 series_update.py --full       # 全量重跑
    python3 series_update.py --no-pdf     # 只更新 Markdown 与书稿，不动 PDF
"""
import argparse
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent
PY = sys.executable


def run(args: list[str]) -> int:
    print("\n$ python3 " + " ".join(args))
    p = subprocess.run([PY] + args, cwd=str(HERE))
    if p.returncode != 0:
        print("[WARN] 上一步退出码 %d" % p.returncode)
    return p.returncode


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--full", action="store_true", help="全量重跑")
    ap.add_argument("--no-pdf", action="store_true", help="跳过 PDF 反刷")
    args = ap.parse_args()

    inc = [] if args.full else ["--incremental"]

    # 1) 日期主表：已有条目不变，新编号按坚果云 + 导出日补登
    run(["series_dates_build.py"])

    # 2) 新文章 → Markdown
    run(["series_to_md.py", "--series", "all"] + inc)

    # 3) 反刷资料库 PDF（带配图）
    if not args.no_pdf:
        run(["series_repdf.py", "--apply", "--no-backup"] + inc)

    # 4) 重建书稿与 EPUB（分钟级以内，直接全量）
    run(["series_books.py", "--series", "all"])
    run(["series_epub.py", "--all"])

    # 5) 交付文档
    run(["series_report.py"])

    print("\n全部完成。")


if __name__ == "__main__":
    main()
