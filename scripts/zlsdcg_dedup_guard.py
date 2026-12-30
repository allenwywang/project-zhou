#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""zlsdcg 判重状态分布基线自检（publish 前的机械告警闸门）。

为什么需要它
------------
2026-12-25 知识库被批量改写（外链 -> wikilink）之后，判重结果里
`duplicate_exact` 从 2518 静默降到 1985，549 篇**本应精确重复**的文章
被降级成 `review_*` 状态、进入人工复核队列。这种"知识库侧格式改写让
精确重复静默降级"的问题没有任何机械告警，结果一次 20 天的增量产生了
693 条人工复核——口径变了没人知道，直到人工队列爆掉才发现。

本脚本把"判重状态分布"当成一个需要看护的指标：
每轮 prepare 结束后，把本轮 `comparison_results.jsonl` 的状态分布与
上一轮基线 `data/zlsdcg_archive/dedup_baseline.json` 对比，
只要出现"精确重复大幅下降"或"人工复核队列大幅增长"，就判定疑似回归，
打印 [FAIL] 明细并以退出码 1 阻断 publish。

阈值含义
--------
* `--drop-ratio`（默认 0.05）：本轮 `duplicate_exact` 计数相对基线下降
  超过该比例即视为异常。5% 是"正常增量抖动"（站点新增/旧文口径微调）
  与"系统性降级"之间的分界；单轮增量通常只有几十篇，5% 足以捕捉批量
  改写这类量级，又不会被日常新增文章误伤。
* `--review-grow`（默认 0.30）：本轮 `review_*` 队列总数相对基线增长
  超过该比例即视为异常。人工队列的绝对量会随站点体量增长，所以只看
  相对涨幅；30% 容忍一次正常的批次规模波动。

两条规则任一命中即 [FAIL]（退出码 1）。两个阈值都可以命令行覆盖，例如
`--drop-ratio 0.10 --review-grow 0.50` 放宽，或 `--drop-ratio 0.02`
收紧。

怎么用
------
    # 正常自检（prepare 链里会自动调用）
    env -u PYTHONPATH /usr/bin/python3 zlsdcg_dedup_guard.py

    # 只比对、不写基线（排查用）
    env -u PYTHONPATH /usr/bin/python3 zlsdcg_dedup_guard.py --dry-run

    # 确认是预期变更时（例如刚修好口径，duplicate_exact 反而上升），
    # 用 --accept 确认本轮结果，并把本轮写回基线
    env -u PYTHONPATH /usr/bin/python3 zlsdcg_dedup_guard.py --accept

基线更新规则：**基线总是随最新一轮更新**。正常不超阈值时也会写回本轮
（未超阈值时等价于自动 --accept）；超阈值时默认**不写**，避免把一次
静默降级固化成新基线；确认无误后用 `--accept` 显式写回。

退出码
------
    0 = [OK]（含基线首次创建）/ [WARN]（数据不完整但可继续）
    1 = [FAIL] 疑似回归，已阻断
    2 = 输入文件缺失或无法解析
"""

from __future__ import annotations

import argparse
import datetime
import json
import os
import sys
from collections import Counter, OrderedDict

REVIEW_PREFIX = "review_"
DEFAULT_DROP_RATIO = 0.05
DEFAULT_REVIEW_GROW = 0.30
MAX_AFFECTED_SHOWN = 20


def _here(*parts):
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), *parts)


def default_paths():
    # 脚本在 <proj>/scripts/ 下，数据在 <proj>/data/zlsdcg_archive/
    proj = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    work = os.path.join(proj, "data", "zlsdcg_archive")
    return (
        os.path.join(work, "comparison_results.jsonl"),
        os.path.join(work, "dedup_baseline.json"),
        os.path.join(work, "kb_index_summary.json"),
    )


def load_results(path):
    """读 comparison_results.jsonl，返回 (status_counts, status_index, total)。

    status_index: {status: {id: title}}，用于报出受影响条目。
    """
    counts = Counter()
    index = OrderedDict()
    total = 0
    with open(path, "r", encoding="utf-8") as fh:
        for lineno, raw in enumerate(fh, 1):
            line = raw.strip()
            if not line:
                continue
            try:
                item = json.loads(line)
            except ValueError as exc:
                raise SystemExit("[错误] %s 第 %d 行不是合法 JSON：%s" % (path, lineno, exc))
            if not isinstance(item, dict):
                continue
            status = item.get("status") or "unknown"
            ident = item.get("id")
            if ident is None:
                ident = "line-%d" % lineno
            counts[status] += 1
            index.setdefault(status, OrderedDict())
            index[status][str(ident)] = item.get("title") or ""
            total += 1
    return counts, index, total


def kb_article_count(path):
    """知识库 MD 文章总数（取不到就返回 None，不因此判定失败）。"""
    try:
        with open(path, "r", encoding="utf-8") as fh:
            data = json.load(fh)
    except (OSError, ValueError):
        return None
    for key in ("md_total_indexed", "kb_articles"):
        value = data.get(key)
        if isinstance(value, int):
            return value
    collections = data.get("collection_counts")
    if isinstance(collections, dict):
        total = 0
        for entry in collections.values():
            if isinstance(entry, dict):
                n = entry.get("indexed")
                if isinstance(n, int):
                    total += n
        if total:
            return total
    return None


def review_total(counts):
    return sum(n for status, n in counts.items() if status.startswith(REVIEW_PREFIX))


def build_baseline(counts, index, total, kb_articles):
    return OrderedDict([
        ("generated_at", datetime.datetime.now().astimezone().isoformat(timespec="seconds")),
        ("compared_total", total),
        ("status_counts", OrderedDict(sorted(counts.items()))),
        ("duplicate_exact", counts.get("duplicate_exact", 0)),
        ("review_total", review_total(counts)),
        ("kb_articles", kb_articles),
        ("status_index", OrderedDict(
            (status, OrderedDict(index[status])) for status in sorted(index)
        )),
    ])


def save_baseline(path, baseline):
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(baseline, fh, ensure_ascii=False, indent=2)
        fh.write("\n")


def load_baseline(path):
    try:
        with open(path, "r", encoding="utf-8") as fh:
            data = json.load(fh)
    except (OSError, ValueError):
        return None
    return data if isinstance(data, dict) else None


def affected_entries(baseline, current_index):
    """基线里是 duplicate_exact、本轮不再是 duplicate_exact 的条目。"""
    base_dup = (baseline.get("status_index") or {}).get("duplicate_exact") or {}
    affected = []
    for ident, title in base_dup.items():
        new_status = None
        for status, items in current_index.items():
            if ident in items:
                new_status = status
                break
        if new_status != "duplicate_exact":
            affected.append((ident, title, new_status or "missing"))
    return affected


def fmt_counts(counts):
    if not counts:
        return "(空)"
    return ", ".join("%s=%d" % (s, counts[s]) for s in sorted(counts))


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="zlsdcg 判重状态分布基线自检（publish 前机械告警闸门）")
    parser.add_argument("--results", default=None, help="comparison_results.jsonl 路径")
    parser.add_argument("--baseline", default=None, help="dedup_baseline.json 路径")
    parser.add_argument("--kb-summary", default=None, help="kb_index_summary.json 路径（取 kb 文章数）")
    parser.add_argument("--drop-ratio", type=float, default=DEFAULT_DROP_RATIO,
                        help="duplicate_exact 相对基线下降超过该比例即判回归（默认 %.2f）" % DEFAULT_DROP_RATIO)
    parser.add_argument("--review-grow", type=float, default=DEFAULT_REVIEW_GROW,
                        help="review_* 队列相对基线增长超过该比例即判回归（默认 %.2f）" % DEFAULT_REVIEW_GROW)
    parser.add_argument("--accept", action="store_true",
                        help="确认是预期变更：即使超阈值也判 OK，并把本轮写回基线")
    parser.add_argument("--dry-run", action="store_true",
                        help="只比对，不写基线")
    args = parser.parse_args(argv)

    d_results, d_baseline, d_kb = default_paths()
    results_path = args.results or d_results
    baseline_path = args.baseline or d_baseline
    kb_path = args.kb_summary or d_kb

    if not os.path.exists(results_path):
        print("[错误] 找不到 %s（先跑 zlsdcg_compare.py）" % results_path)
        return 2

    try:
        counts, index, total = load_results(results_path)
    except SystemExit as exc:
        print(str(exc))
        return 2
    if total == 0:
        print("[WARN] %s 为空，跳过判重状态自检" % results_path)
        return 0

    kb_articles = kb_article_count(kb_path)
    cur_dup = counts.get("duplicate_exact", 0)
    cur_review = review_total(counts)
    baseline = load_baseline(baseline_path)

    if baseline is None:
        new_baseline = build_baseline(counts, index, total, kb_articles)
        if args.dry_run:
            print("[WARN] 基线不存在（%s），--dry-run 不创建；本轮分布：%s" % (baseline_path, fmt_counts(counts)))
            return 0
        save_baseline(baseline_path, new_baseline)
        print("[OK] 基线不存在，已创建 %s" % baseline_path)
        print("[OK] 本轮基线已建立：总数 %d，duplicate_exact %d，review_* 合计 %d，kb 文章数 %s"
              % (total, cur_dup, cur_review, kb_articles if kb_articles is not None else "未知"))
        return 0

    base_counts = baseline.get("status_counts") or {}
    base_dup = baseline.get("duplicate_exact")
    if not isinstance(base_dup, int):
        base_dup = base_counts.get("duplicate_exact", 0)
    base_review = baseline.get("review_total")
    if not isinstance(base_review, int):
        base_review = review_total(base_counts)
    base_total = baseline.get("compared_total")

    drop_abs = base_dup - cur_dup
    drop_ratio = (drop_abs / base_dup) if base_dup > 0 else 0.0
    grow_abs = cur_review - base_review
    grow_ratio = (grow_abs / base_review) if base_review > 0 else 0.0

    drop_hit = base_dup > 0 and drop_ratio > args.drop_ratio
    grow_hit = base_review > 0 and grow_ratio > args.review_grow

    print("判重状态分布自检：总数 %d（基线 %s），duplicate_exact %d（基线 %d），review_* 合计 %d（基线 %d）"
          % (total, base_total if base_total is not None else "未知",
             cur_dup, base_dup, cur_review, base_review))
    print("  阈值：drop-ratio %.2f（当前下降 %.2f%%），review-grow %.2f（当前增长 %.2f%%）"
          % (args.drop_ratio, drop_ratio * 100, args.review_grow, grow_ratio * 100))

    if (drop_hit or grow_hit) and not args.accept:
        print("[FAIL] 疑似判重口径回归（知识库格式改写导致精确重复被静默降级）")
        print("  触发条件：duplicate_exact 下降超阈值 = %s；review_* 队列增长超阈值 = %s"
              % (drop_hit, grow_hit))
        print("  本轮状态计数：%s" % fmt_counts(counts))
        print("  基线状态计数：%s" % fmt_counts(base_counts))
        for status in sorted(set(counts) | set(base_counts)):
            cur = counts.get(status, 0)
            base = base_counts.get(status, 0)
            print("    %-24s 本轮 %5d  基线 %5d  差额 %+d" % (status, cur, base, cur - base))
        affected = affected_entries(baseline, index)
        print("  受影响条目（基线为 duplicate_exact、本轮不再是）共 %d 个，最多显示 %d 个："
              % (len(affected), MAX_AFFECTED_SHOWN))
        for ident, title, new_status in affected[:MAX_AFFECTED_SHOWN]:
            print("    id=%s  新状态=%s  标题=%s" % (ident, new_status, title))
        if len(affected) > MAX_AFFECTED_SHOWN:
            print("    ...（其余 %d 个省略）" % (len(affected) - MAX_AFFECTED_SHOWN))
        print("  处置：确认无误后加 --accept 重跑以更新基线；否则先查知识库侧格式改动")
        return 1

    # 未超阈值，或已 --accept：写回基线（基线总是随最新一轮更新）
    if args.dry_run:
        print("[OK] 未发现判重分布异常；--dry-run 不写基线")
        return 0

    new_baseline = build_baseline(counts, index, total, kb_articles)
    save_baseline(baseline_path, new_baseline)
    if drop_hit or grow_hit:
        print("[OK] 已 --accept 确认预期变更，并更新基线 %s" % baseline_path)
    else:
        print("[OK] 判重状态分布正常，并更新基线 %s" % baseline_path)
    print("[OK] 摘要：duplicate_exact %d（基线 %d，%+.2f%%），review_* %d（基线 %d，%+.2f%%），总数 %d，kb 文章数 %s"
          % (cur_dup, base_dup, -drop_ratio * 100, cur_review, base_review, grow_ratio * 100,
             total, kb_articles if kb_articles is not None else "未知"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
