#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""微信正文兜底：直抓失败的少数文章，用腾讯文档剪藏补回正文。

背景（2026-12-30）：`wechat_archive.py --content-only` 直抓 mp.weixin.qq.com 公开页，
少数文章会因服务端限频/空响应/签名过期拿不到正文。本脚本用腾讯文档「网页剪藏」
（mcporter tencent-docs: scrape_url → scrape_progress → get_content）兜底，只补
**直抓失败**的少数篇，不做批量抓取。

口径（用户 2026-12-30 确认）：
- 直抓为主，剪藏只兜直抓失败的篇；
- 剪藏只有纯文字、无图片 → 兜底稿无 `<img>` 引用，PDF 渲染自然缺图；
- 剪藏有 profile 页失败、需 sn/chksm 完整链接等限制，失败即放弃并记账，不硬凑。

用法：
    # 从失败台账里挑可兜底的（排除违规/删除等永久失效）
    scripts/wechat_clip_fallback.py --from-failed
    # 或直接给链接文件（一行一个 URL）
    scripts/wechat_clip_fallback.py --links-file /tmp/links.txt
    # 只看会写哪些文件，不真的调剪藏
    scripts/wechat_clip_fallback.py --from-failed --dry-run

产物：
    <公众号直采>/<YYYY>/<YYYYMMDD>_<标题>.md   （与直抓稿同格式、同 source）
    data/wechat_archive/clipped.jsonl          （兜底台账：link/title/状态/时间）
"""

import json
import os
import re
import subprocess
import sys
import time
from datetime import datetime, timezone, timedelta

TZ = timezone(timedelta(hours=8))

WORK_ROOT = os.environ.get(
    "DOC_INGEST_WORKDIR", os.path.join(os.path.expanduser("~"), ".doc-ingest")
)
DATA_DIR = os.path.join(WORK_ROOT, "data", "wechat_archive")
ARTICLES = os.path.join(DATA_DIR, "articles.jsonl")
FAILED = os.path.join(DATA_DIR, "failed.jsonl")
CLIPPED = os.path.join(DATA_DIR, "clipped.jsonl")

OBSIDIAN_DIR = os.environ.get(
    "OBSIDIAN_ARCHIVE_DIR",
    "/Users/allenwywang/allen个人项目/历史学习资料/历史学习/raw/articles/茶馆杂谈/公众号直采",
)
NICKNAME = os.environ.get("TEA_NICKNAME", "周先生的茶馆四代目")

MCPORTER = os.environ.get("MCPORTER", "mcporter")
CLIP_TASK = os.environ.get("CLIP_TASK", "tencent-docs")

# 永久失效：剪藏也拿不到（文章被删/违规），不纳入兜底
PERMANENT_REASONS = (
    "文章被删除",
    "违规",
    "已迁移",
    "屏蔽",
    "永久失效",
)


def log(msg):
    print(msg, flush=True)


def _safe_title(s):
    s = re.sub(r"[\\/:*?\"<>|\r\n\t]+", " ", s or "")
    s = re.sub(r"\s+", " ", s).strip().strip(".")
    if not s:
        s = "无标题"
    return s[:60].rstrip()


def _yaml_str(s):
    return '"' + (s or "").replace("\\", "\\\\").replace('"', '\\"') + '"'


def find_existing_md(fname):
    """递归查同名 MD（公众号直采已按年分层，只看顶层会重复入库）。"""
    for root, _dirs, files in os.walk(OBSIDIAN_DIR):
        if fname in files:
            return os.path.join(root, fname)
    return None


def load_jsonl(path):
    out = []
    if not os.path.exists(path):
        return out
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line:
                continue
            try:
                out.append(json.loads(line))
            except Exception:
                continue
    return out


def load_articles():
    return load_jsonl(ARTICLES)


def mcporter_call(fn, args, timeout=180):
    """调 mcporter tencent-docs 工具，返回解析后的 JSON。"""
    cmd = [MCPORTER, "call", CLIP_TASK, fn, "--args", json.dumps(args, ensure_ascii=False)]
    proc = subprocess.run(
        cmd, capture_output=True, text=True, timeout=timeout, env=dict(os.environ)
    )
    out = (proc.stdout or "").strip()
    if proc.returncode != 0 and not out:
        raise RuntimeError("mcporter 失败: %s" % ((proc.stderr or "").strip()[:300]))
    # stdout 前面可能混有日志行，取最后一个 JSON 对象
    for idx in range(len(out)):
        if out[idx] == "{":
            try:
                return json.loads(out[idx:])
            except Exception:
                continue
    raise RuntimeError("mcporter 返回无法解析: %s" % out[:300])


def clip_article(url, wait_s=180):
    """剪藏一篇文章，返回正文纯文本；失败抛异常。"""
    task = mcporter_call("scrape_url", {"url": url})
    task_id = task.get("task_id")
    if not task_id:
        raise RuntimeError("scrape_url 未返回 task_id: %s" % json.dumps(task, ensure_ascii=False)[:200])

    deadline = time.time() + wait_s
    file_id = None
    title = ""
    while time.time() < deadline:
        prog = mcporter_call("scrape_progress", {"task_id": task_id})
        status = prog.get("status")
        if status == 2:
            file_id = prog.get("file_id")
            title = prog.get("title") or ""
            break
        if status == 3:
            raise RuntimeError("剪藏失败(status=3)")
        time.sleep(5)
    if not file_id:
        raise RuntimeError("剪藏超时")

    content = mcporter_call("get_content", {"file_id": file_id})
    text = content.get("content") or ""
    if not text.strip():
        raise RuntimeError("剪藏内容为空")
    return title, text


def clean_clip_text(text, title=""):
    """去掉剪藏页头（源地址/剪存时间/作者|公众号|时间/重复标题），留下正文。

    剪藏返回的实际形态（实测 2026-12-30）：
        <标题>源地址：点击跳转原网页
        剪存时间：2026-12-30 13:20作者 | 公众号 | 2026-11-05 19:43正文第一句……
    即「标题、源地址、剪存时间、作者行」都黏在正文前面，必须逐段剥掉。
    """
    text = (text or "").replace("\r\n", "\n")
    text = re.sub(r"源地址[:：]\s*点击跳转原网页", "", text)
    text = re.sub(r"剪存时间[:：]\s*\d{4}-\d{2}-\d{2}\s*\d{1,2}:\d{2}(:\d{2})?", "", text)
    # 残留的「作者 | 公众号 | 发布时间」头（可能在第 2 行，逐行匹配）
    text = re.sub(
        r"^[^\n]{0,60}?\|\s*[^|\n]{0,60}\|\s*\d{4}-\d{2}-\d{2}\s*\d{1,2}:\d{2}",
        "",
        text,
        count=1,
        flags=re.M,
    )
    text = text.lstrip()
    if title and text.startswith(title):
        text = text[len(title):]
    paragraphs = [ln.strip() for ln in text.split("\n")]
    return "\n\n".join(p for p in paragraphs if p).strip()


def candidate_links(mode, links_file, dry_run):
    """返回待兜底的 (link, title, publish_time) 列表。"""
    arts = {a.get("link", "").split("#")[0]: a for a in load_articles()}
    picked = []
    if mode == "links":
        with open(links_file, encoding="utf-8") as fh:
            for line in fh:
                link = line.strip()
                if not link or link.startswith("#"):
                    continue
                rec = arts.get(link.split("#")[0], {})
                picked.append((link, rec.get("title", ""), rec.get("publish_time", 0)))
        return picked

    # --from-failed：失败台账里去掉永久失效的
    seen = set()
    for rec in load_jsonl(FAILED):
        reason = rec.get("reason") or ""
        if any(k in reason for k in PERMANENT_REASONS):
            continue
        link = (rec.get("link") or "").split("#")[0]
        if not link or link in seen:
            continue
        seen.add(link)
        base = arts.get(link, {})
        picked.append((link, rec.get("title") or base.get("title", ""), base.get("publish_time", 0)))
    return picked


def main():
    import argparse

    ap = argparse.ArgumentParser(description="微信正文兜底（腾讯文档剪藏）")
    ap.add_argument("--from-failed", action="store_true", help="从失败台账挑可兜底的")
    ap.add_argument("--links-file", default="", help="链接清单（一行一个 URL）")
    ap.add_argument("--dry-run", action="store_true", help="只列出将写哪些文件")
    ap.add_argument("--wait", type=int, default=180, help="单篇剪藏等待秒数")
    args = ap.parse_args()

    if not args.from_failed and not args.links_file:
        ap.error("需要 --from-failed 或 --links-file")

    picks = candidate_links("links" if args.links_file else "failed",
                            args.links_file, args.dry_run)
    if not picks:
        log("[OK] 没有可兜底的文章")
        return 0

    log("待兜底 %d 篇" % len(picks))
    n_ok = n_skip = n_fail = 0
    for link, title, ts in picks:
        rec = {"link": link, "title": title, "at": datetime.now(TZ).isoformat()}
        try:
            dt = datetime.fromtimestamp(int(ts), TZ) if ts else datetime.now(TZ)
        except Exception:
            dt = datetime.now(TZ)
        fname = "%s_%s.md" % (dt.strftime("%Y%m%d"), _safe_title(title))
        dest = os.path.join(OBSIDIAN_DIR, dt.strftime("%Y"), fname)
        existing = find_existing_md(fname)
        if existing and not args.dry_run:
            log("[SKIP] 已存在 %s" % existing)
            rec["status"] = "skipped_existing"
            rec["path"] = existing
            append_clipped(rec)
            n_skip += 1
            continue
        if args.dry_run:
            log("[DRY] 将写 %s" % dest)
            continue
        try:
            clip_title, text = clip_article(link, wait_s=args.wait)
        except Exception as exc:
            log("[FAIL] %s: %s" % (title or link[:60], exc))
            rec["status"] = "failed"
            rec["error"] = str(exc)[:300]
            append_clipped(rec)
            n_fail += 1
            continue
        body = clean_clip_text(text, title)
        if not body.strip():
            log("[FAIL] %s: 清洗后正文为空" % (title or link[:60]))
            rec["status"] = "failed"
            rec["error"] = "empty after clean"
            append_clipped(rec)
            n_fail += 1
            continue
        final_title = (clip_title or title or "无标题").strip()
        front = "\n".join([
            "---",
            "title: %s" % _yaml_str(final_title),
            "author: %s" % _yaml_str("周老师本尊"),
            "date: %s" % _yaml_str(dt.strftime("%Y-%m-%d %H:%M")),
            "source: %s" % _yaml_str(link),
            "account: %s" % _yaml_str(NICKNAME),
            "---",
        ])
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        with open(dest, "w", encoding="utf-8") as fh:
            fh.write(front + "\n\n# %s\n\n%s\n" % (final_title, body))
        log("[OK] %s -> %s" % (final_title, dest))
        rec["status"] = "clipped"
        rec["path"] = dest
        rec["chars"] = len(body)
        append_clipped(rec)
        n_ok += 1

    if not args.dry_run:
        log("[DONE] 兜底 %d 篇 / 跳过 %d 篇 / 失败 %d 篇" % (n_ok, n_skip, n_fail))
    return 0


def append_clipped(rec):
    os.makedirs(os.path.dirname(CLIPPED), exist_ok=True)
    with open(CLIPPED, "a", encoding="utf-8") as fh:
        fh.write(json.dumps(rec, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    sys.exit(main())
