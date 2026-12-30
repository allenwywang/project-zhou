#!/usr/bin/env python3
"""Merge independent review decisions and stage only evidence-backed new posts."""
import collections
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORK = ROOT / "data" / "zlsdcg_archive"
KB = Path("/Users/allenwywang/allen个人项目/历史学习资料/历史学习/raw/articles/茶馆杂谈/公众号直采")
KB_ROOT = Path("/Users/allenwywang/allen个人项目/历史学习资料/历史学习/raw/articles/茶馆杂谈")
EXCLUDE_FILE = ROOT / "scripts" / "zlsdcg_exclude.json"


def read_jsonl(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line]


def excluded_rules():
    """排除清单：title 命中关键词的文章不纳入知识库（如独立系列，暂不收录）。"""
    if not EXCLUDE_FILE.is_file():
        return []
    try:
        data = json.loads(EXCLUDE_FILE.read_text(encoding="utf-8"))
    except Exception:
        return []
    return [rule for rule in data.get("rules", []) if rule.get("keyword")]


def published_articles():
    """知识库中已归档文章的标识索引：wordpress_id 与来源链接 -> 文件路径。"""
    mapping = {}
    for path in KB.rglob("*.md"):
        try:
            head = path.read_text(encoding="utf-8")
        except OSError:
            continue
        # 只取 YAML frontmatter：12-25 日期复核在部分文件里加了很长的 date_note，
        # 会把 wordpress_id/source 挤出前 600 字（2119、6994 因此被误报缺失决定）。
        if head.startswith("---"):
            end = head.find("\n---", 3)
            if end > 0:
                head = head[:end]
        else:
            head = head[:600]
        identifier = re.search(r'^wordpress_id:\s*"?(\d+)"?\s*$', head, re.M)
        if identifier:
            mapping.setdefault(identifier.group(1), str(path))
        source = re.search(r'^source:\s*"([^"]+)"\s*$', head, re.M)
        if source:
            mapping.setdefault(source.group(1), str(path))
    return mapping


def previous_decisions():
    """上一轮已验收的复核决定（history/<日期>/review_decisions.json，取最新一轮）。

    增量模式下历史帖不进入人工复核队列，改由这里承接上轮判定。
    """
    history = WORK / "history"
    if not history.is_dir():
        return {}, ""
    rounds = sorted(p for p in history.iterdir() if p.is_dir() and (p / "review_decisions.json").is_file())
    if not rounds:
        return {}, ""
    latest = rounds[-1]
    try:
        data = json.loads((latest / "review_decisions.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}, ""
    return data, latest.name


def kb_by_basename():
    """知识库文件名 -> 文件路径（知识库已按年份分层，旧证据路径会失效，
    承接上轮判定时用文件名重新定位证据）。"""
    mapping = {}
    for path in KB_ROOT.rglob("*.md"):
        mapping.setdefault(path.name, str(path))
    return mapping


def kb_by_title():
    """知识库文件标题（去掉日期前缀）-> 文件路径，用于旧证据文件被改名时重新定位。"""
    mapping = {}
    for path in KB_ROOT.rglob("*.md"):
        stem = path.stem
        stem = re.sub(r"^[\d]{4,8}[_\-]?", "", stem).strip()
        if stem:
            mapping.setdefault(stem, str(path))
    return mapping


def norm_title(text):
    """标题归一化：去掉标点与空白，只比实质文字。"""
    return re.sub(r"[\W_]+", "", text or "")


def main():
    results = read_jsonl(WORK / "comparison_results.jsonl")
    decisions = {}
    incomplete = []
    expected = {}
    for batch in sorted((WORK / "semantic_batches").glob("batch-*.json")):
        number = batch.stem.split("-")[-1]
        expected[WORK / "review_decisions" / f"semantic-{number}.json"] = {
            row["id"] for row in json.loads(batch.read_text(encoding="utf-8"))}
    for path in sorted(expected):
        if not path.is_file():
            incomplete.append(f"missing decision file: {path.name}")
            continue
        try:
            rows = json.loads(path.read_text(encoding="utf-8"))
        except Exception as exc:
            incomplete.append(f"{path}: {exc}")
            continue
        ids = [row.get("id") for row in rows if isinstance(row, dict)]
        if len(ids) != len(set(ids)) or set(ids) != expected[path]:
            incomplete.append(f"{path}: output IDs do not exactly match its batch")
            continue
        for row in rows:
            if row.get("decision") not in ("new", "duplicate", "uncertain"):
                incomplete.append(f"{path}: invalid decision {row.get('id')}")
                continue
            if row.get("decision") == "duplicate" and not row.get("evidence_path"):
                incomplete.append(f"{path}: duplicate lacks evidence {row.get('id')}")
                continue
            decisions[int(row["id"])] = row
    # comparison_results uses the authoritative text normalization. These hashes
    # supersede the older preview field cached in kb_index.json.
    exact_kb = {row["id"]: row["kb_exact_body"][0] for row in results
                if row["status"] == "duplicate_exact" and row["kb_exact_body"]}
    for post_id, path in exact_kb.items():
        decisions[post_id] = {"id": post_id, "decision": "duplicate",
                              "confidence": 1.0, "evidence_path": path,
                              "reason": "统一正文规范化后SHA-256完全一致，机械判重"}
    # 排除清单优先：命中关键词的文章一律不入库（否则用户手工删掉的文章会被重新发布）。
    excluded = 0
    for row in results:
        for rule in excluded_rules():
            if rule["keyword"] in (row.get("title") or ""):
                decisions[row["id"]] = {"id": row["id"], "decision": "duplicate",
                                        "confidence": 1.0,
                                        "evidence_path": "excluded:" + rule["keyword"],
                                        "reason": "按排除清单不纳入知识库：" + rule.get("reason", "")}
                excluded += 1
                break
    # 增量重跑：文章已在知识库（同一 wordpress_id 或同一来源链接）即视为已归档，
    # 不再重复发布。机械判重兜不住两种情况——纯图片/空正文文章无从比对，
    # 以及知识库副本被脱敏改写（姓名占位）导致正文哈希不再相等。
    published = published_articles()
    archived = 0
    for row in results:
        if row["id"] in decisions and decisions[row["id"]]["decision"] == "duplicate":
            continue
        evidence = published.get(str(row["id"])) or published.get(row["link"])
        if not evidence:
            continue
        decisions[row["id"]] = {"id": row["id"], "decision": "duplicate",
                                "confidence": 1.0, "evidence_path": evidence,
                                "reason": "同一 wordpress_id/来源链接已在知识库归档（增量重跑不重复发布）"}
        archived += 1
    # 增量承接：历史帖子（本轮不新增）若落入复核队列，不进人工队列，
    # 沿用上一轮已验收的判定。证据路径消失时不承接，交给下面的默认判定。
    carry, carry_round = previous_decisions()
    basenames = kb_by_basename() if carry else {}
    titles = kb_by_title() if carry else {}
    carried = 0
    for row in results:
        if row["id"] in decisions:
            continue
        prior = carry.get(str(row["id"])) or carry.get(row["id"])
        prior = prior if isinstance(prior, dict) else {}
        prior_duplicate = prior.get("decision") == "duplicate"
        evidence = prior.get("evidence_path") or ""
        if evidence and ":" not in evidence and not Path(evidence).exists():
            # 证据文件被年份分层迁移或改名，按文件名/标题重新定位。
            evidence = (basenames.get(Path(evidence).name)
                        or titles.get(re.sub(r"^[\d]{4,8}[_\-]?", "",
                                             Path(evidence).stem).strip()) or "")
        if not evidence and prior_duplicate:
            # 旧证据彻底失效：退到本轮最近匹配。同标题的知识库副本优先，
            # 否则要求相似度达标。
            nearest = row.get("nearest") or {}
            near_path = nearest.get("path") or ""
            same_title = False
            if near_path:
                stem = re.sub(r"^[\d]{4,8}[_\-]?", "", Path(near_path).stem).strip()
                same_title = norm_title(stem) == norm_title(row.get("title") or "")
            if near_path and (same_title or (nearest.get("body_similarity") or 0) >= 0.90):
                evidence = near_path
        if prior_duplicate and evidence:
            decisions[row["id"]] = {"id": row["id"], "decision": "duplicate",
                                    "confidence": prior.get("confidence", 0.9),
                                    "evidence_path": evidence,
                                    "reason": f"沿用上轮（{carry_round}）已验收判定："
                                              + str(prior.get("reason", "")),
                                    "carried_over_from": carry_round}
            carried += 1
        elif prior_duplicate:
            decisions[row["id"]] = {"id": row["id"], "decision": "uncertain",
                                    "confidence": prior.get("confidence", 0.5),
                                    "evidence_path": "",
                                    "reason": f"上轮（{carry_round}）判为重复，但知识库已找不到对应证据，"
                                              "保守保留待确认",
                                    "carried_over_from": carry_round}
            carried += 1
        elif prior:
            decisions[row["id"]] = {"id": row["id"], "decision": "uncertain",
                                    "confidence": prior.get("confidence", 0.5),
                                    "evidence_path": "",
                                    "reason": f"上轮（{carry_round}）判定为新增，保守保留待确认",
                                    "carried_over_from": carry_round}
            carried += 1
    review_ids = {row["id"] for row in results if row["status"] != "candidate_new"
                  or row["nearest"] and row["nearest"]["body_similarity"] >= 0.90
                  or row["site_exact_body_ids"]}
    for post_id in review_ids:
        row = decisions.get(post_id)
        if row is None:
            incomplete.append(f"missing reviewed decision: {post_id}")
    # Default for unreviewed candidates is new: no KB near match or exact match.
    for row in results:
        # 已有判定的（机械判重、已归档）不被默认值覆盖。
        if row["id"] not in review_ids and row["id"] not in decisions:
            decisions[row["id"]] = {"id": row["id"], "decision": "new",
                                     "confidence": 1.0, "evidence_path": "",
                                     "reason": "标题、正文均无知识库命中，且站内无重复ID"}
    # A site-exact group retains the oldest ID; all other IDs are copies.
    groups = {}
    for row in results:
        if row["site_exact_body_ids"]:
            ids = tuple(sorted([row["id"]] + row["site_exact_body_ids"]))
            groups[ids] = row["date"]
    for ids in sorted(groups):
        keeper = ids[0]
        for post_id in ids[1:]:
            decisions[post_id] = {"id": post_id, "decision": "duplicate",
                                   "confidence": 1.0, "evidence_path": f"site:{keeper}",
                                   "reason": "站内正文完全重复，保留最早文章ID"}
    # Preserve variants containing meaningful added/deleted content. An empty
    # text fingerprint is not evidence of a media-only article being a copy.
    index = {item["path"]: item for item in
             json.loads((WORK / "kb_index.json").read_text())["markdown"]}
    for row in results:
        if not row["kb_exact_body"]:
            continue
        valid_paths = []
        for path in row["kb_exact_body"]:
            if index[path]["body"].strip():
                valid_paths.append(path)
        if row["status"] == "duplicate_exact" and valid_paths:
            decisions[row["id"]].update({"evidence_path": valid_paths[0],
                                         "reason": "统一正文规范化后SHA-256完全一致，机械判重"})
        elif row["status"] == "review_empty_body" and not valid_paths:
            # 已归档判定（同一 wordpress_id/来源链接）优先，不把它翻回“新增”。
            if decisions[row["id"]]["decision"] != "duplicate":
                decisions[row["id"]] = {"id": row["id"], "decision": "new",
                                        "confidence": 1.0, "evidence_path": "",
                                        "reason": "纯图片正文，旧空文本稿不构成重复证据"}
    if incomplete:
        (WORK / "review_incomplete.json").write_text(
            json.dumps(incomplete, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"复核尚未完整：{len(incomplete)} 项；禁止发布")
        return 2
    # Never auto-accept low-confidence or uncertain decisions as duplicates.
    uncertain = [row for row in decisions.values()
                 if row["decision"] == "uncertain"]
    if uncertain:
        print(f"仍有 {len(uncertain)} 篇无法确认，按新增候选保留并单列")
        for row in uncertain:
            row["decision"] = "new"
            row["reason"] = "复核无法确认已有正文，保守保留；" + row.get("reason", "")
    output = {str(key): decisions[key] for key in sorted(decisions)}
    (WORK / "review_decisions.json").write_text(
        json.dumps(output, ensure_ascii=False, indent=2), encoding="utf-8")
    counts = collections.Counter(row["decision"] for row in decisions.values())
    (WORK / "review_summary.json").write_text(json.dumps(
        {"total": len(decisions), "counts": counts,
         "uncertain_kept_new": [row["id"] for row in uncertain]}, ensure_ascii=False, indent=2),
        encoding="utf-8")
    print(json.dumps({"total": len(decisions), "counts": counts,
                      "already_archived": archived, "excluded": excluded,
                      "carried_over": carried, "carry_round": carry_round,
                      "uncertain_kept_new": len(uncertain)}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
