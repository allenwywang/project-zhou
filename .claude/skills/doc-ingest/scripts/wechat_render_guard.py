#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""公众号直采目录防重复入库守卫（只读）。

用途：知识库目录改版（如按年分层）后，"目标已存在就跳过" 这类逻辑一旦没跟着改，
就会把已归档的旧稿当成新文章重复写入。2026-12-30 就因此在目录顶层重复写入 1062 篇
2023~2025 旧稿。本守卫在渲染前后各跑一次，把这类事故挡在发生前。

检查项：
  1. 顶层扁平 MD 数量（分层后顶层只应留非公众号文件，如系列索引）
  2. 顶层扁平 MD 与年份目录同名（重复入库的直接证据）
  3. 个人站（source=zlsdcg.com）的 MD 在最近 24h 被改动（公众号管线越界）
  4. post 模式：最近 24h 新增/改动的公众号 MD 数 vs 预期新增文章数（--expect-new）

退出码：0 = [OK]；1 = [FAIL]（发现重复/越界迹象，调用方应阻断）；2 = 输入不可用（目录缺失等）
"""

import argparse
import json
import os
import re
import sys
import time

DEFAULT_OBS = ("/Users/allenwywang/allen个人项目/历史学习资料/历史学习/raw/articles/"
               "茶馆杂谈/公众号直采")
SOURCE_RE = re.compile(r"^source:\s*(.+?)\s*$", re.M)


def md_source(path):
    try:
        with open(path, "r", encoding="utf-8", errors="ignore") as fh:
            head = fh.read(2000)
    except OSError:
        return ""
    m = SOURCE_RE.search(head)
    return m.group(1).strip() if m else ""


def collect(obs):
    flat = []
    years = {}
    for name in sorted(os.listdir(obs)):
        full = os.path.join(obs, name)
        if os.path.isfile(full) and name.endswith(".md"):
            flat.append(name)
        elif os.path.isdir(full):
            years[name] = [f for f in sorted(os.listdir(full)) if f.endswith(".md")]
    return flat, years


def main(argv=None):
    ap = argparse.ArgumentParser(description="公众号直采目录防重复入库守卫")
    ap.add_argument("--obs-dir", default=os.environ.get("OBSIDIAN_ARCHIVE_DIR", DEFAULT_OBS))
    ap.add_argument("--mode", choices=["pre", "post"], default="pre",
                    help="pre=渲染前检查；post=渲染后核对新增量")
    ap.add_argument("--expect-new", type=int, default=-1,
                    help="post 模式：本轮预期新增文章数（-1=不检查）")
    ap.add_argument("--tolerance", type=int, default=5,
                    help="post 模式：允许的超额篇数（默认 5）")
    ap.add_argument("--flat-limit", type=int, default=5,
                    help="顶层扁平 MD 允许数量（默认 5）")
    ap.add_argument("--window-hours", type=float, default=24.0,
                    help="post 模式：统计最近多少小时内被写入的 MD（默认 24）")
    ap.add_argument("--json-out", default="")
    args = ap.parse_args(argv)

    obs = os.path.expanduser(args.obs_dir)
    if not os.path.isdir(obs):
        print("[FAIL] 公众号直采目录不存在：%s" % obs)
        return 2

    flat, years = collect(obs)
    problems = []

    # 1. 顶层扁平 MD 数量
    if len(flat) > args.flat_limit:
        problems.append("顶层扁平 MD %d 个（上限 %d）：分层后顶层只应留非公众号文件"
                        % (len(flat), args.flat_limit))
    # 2. 顶层与年份目录同名 = 重复入库
    dup = []
    for name in flat:
        for ydir, files in years.items():
            if name in files:
                dup.append("%s/%s" % (ydir, name))
                break
    if dup:
        problems.append("顶层与年份目录同名 %d 个（重复入库迹象）：%s"
                        % (len(dup), ", ".join(dup[:5])))
    # 3. 个人站 MD 被公众号管线改动
    cutoff = time.time() - args.window_hours * 3600
    touched_other = []
    touched_mp = 0
    touched_flat = []
    for name in flat:
        p = os.path.join(obs, name)
        try:
            if os.path.getmtime(p) >= cutoff:
                touched_flat.append(name)
        except OSError:
            continue
    for ydir, files in years.items():
        for name in files:
            p = os.path.join(obs, ydir, name)
            try:
                if os.path.getmtime(p) < cutoff:
                    continue
            except OSError:
                continue
            src = md_source(p)
            if src.startswith("zlsdcg.com"):
                touched_other.append("%s/%s" % (ydir, name))
            elif src.startswith("mp.weixin.qq.com"):
                touched_mp += 1
    if touched_flat:
        problems.append("顶层扁平 MD 在最近 %g 小时内被写入 %d 个（渲染目标应为 <年>/ 目录）：%s"
                        % (args.window_hours, len(touched_flat), ", ".join(touched_flat[:5])))
    if touched_other:
        problems.append("个人站 MD 被改动 %d 个（公众号管线越界）：%s"
                        % (len(touched_other), ", ".join(touched_other[:5])))

    report = {
        "obs_dir": obs,
        "mode": args.mode,
        "flat_md": len(flat),
        "year_dirs": {k: len(v) for k, v in years.items()},
        "dup_flat": len(dup),
        "touched_wechat_24h": touched_mp,
        "touched_zlsdcg_24h": len(touched_other),
        "touched_flat_24h": len(touched_flat),
        "problems": problems,
    }

    # 4. post 模式新增量核对
    if args.mode == "post" and args.expect_new >= 0:
        limit = args.expect_new + args.tolerance
        report["expect_new"] = args.expect_new
        report["touched_limit"] = limit
        if touched_mp > limit:
            problems.append("最近 %g 小时内公众号 MD 被写入 %d 个，超出预期新增 %d + 容差 %d"
                            % (args.window_hours, touched_mp, args.expect_new, args.tolerance))
            report["problems"] = problems

    if args.json_out:
        with open(args.json_out, "w", encoding="utf-8") as fh:
            json.dump(report, fh, ensure_ascii=False, indent=2)

    if problems:
        for p in problems:
            print("[FAIL] %s" % p)
        print("[FAIL] 存在重复入库/越界迹象，阻断后续步骤")
        return 1

    print("[OK] 顶层扁平 MD %d 个，年份目录 %d 个，重复 %d，最近 %g 小时内公众号写入 %d 篇"
          % (len(flat), len(years), len(dup), args.window_hours, touched_mp))
    return 0


if __name__ == "__main__":
    sys.exit(main())
