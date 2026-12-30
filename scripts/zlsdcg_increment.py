#!/usr/bin/env python3
"""把「本轮新增帖子」与「历史帖子」分开，为只同步新增入库提供锚点。

背景：个人站管线每轮都会把全站（~2700 篇）与知识库逐篇重比对。知识库侧
（2026-12-25 外链→wikilink 批量改写）一旦变动，历史帖子会因为正文哈希失配
掉出 duplicate_exact，全量落进人工复核队列——一次 20 天的增量就产生 693 条
复核。蓝奏云通道没有这个问题，因为它有 progress.json 的日期锚点，只处理新条目。

本脚本维护锚点文件 data/zlsdcg_archive/increment_state.json：
  known_ids —— 上一轮及更早已经比对过的站点文章 id 集合
本轮 id 不在 known_ids 里的即为「新增」，只有新增帖进入人工复核批次；
历史帖若状态异常，交给 zlsdcg_finalize_review.py 走机器判定/沿用上轮决定。

首次运行（没有锚点文件）时，全部帖子都算新增——与旧行为一致。
"""
import json
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORK = ROOT / "data" / "zlsdcg_archive"
STATE = WORK / "increment_state.json"
SCOPE = WORK / "review_scope.json"


def read_jsonl(path):
    if not path.is_file():
        return []
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line]


def review_like(row):
    """与 zlsdcg_compact_review.py / zlsdcg_finalize_review.py 一致的「需要复核」判定。"""
    if row["status"] == "duplicate_exact":
        return False
    if row["status"] != "candidate_new":
        return True
    nearest = row.get("nearest") or {}
    return bool((nearest.get("body_similarity") or 0) >= 0.90 or row.get("site_exact_body_ids"))


def main():
    rows = read_jsonl(WORK / "comparison_results.jsonl")
    if not rows:
        print("[WARN] comparison_results.jsonl 为空，跳过增量切分")
        return 0

    known = set()
    if STATE.is_file():
        try:
            known = set(json.loads(STATE.read_text(encoding="utf-8")).get("known_ids") or [])
        except (OSError, ValueError):
            known = set()

    all_ids = [row["id"] for row in rows]
    new_ids = [row["id"] for row in rows if row["id"] not in known]
    new_review = [row["id"] for row in rows if row["id"] in set(new_ids) and review_like(row)]
    historical_review = [row["id"] for row in rows if row["id"] in known and review_like(row)]

    scope = {
        "generated_at": datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds"),
        "total_posts": len(all_ids),
        "known_before": len(known),
        "new_ids": new_ids,
        "new_review_ids": new_review,
        "historical_review_ids": historical_review,
    }
    SCOPE.write_text(json.dumps(scope, ensure_ascii=False, indent=2), encoding="utf-8")

    STATE.write_text(json.dumps({
        "updated_at": scope["generated_at"],
        "known_ids": sorted(known | set(all_ids)),
    }, ensure_ascii=False, indent=2), encoding="utf-8")

    print(json.dumps({
        "total_posts": len(all_ids),
        "known_before": len(known),
        "new_posts": len(new_ids),
        "new_review": len(new_review),
        "historical_review": len(historical_review),
    }, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
