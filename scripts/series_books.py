#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把「系列」目录下已转换的单篇 Markdown 组装成书稿。

输入：KB/raw/articles/茶馆杂谈/系列/<系列名>/<年>/*.md（由 series_to_md.py 产出）
输出：KB/outputs/books/<书名>/

组装规则
- 以**写作日期**为第一主线排序（同日期按篇号）。两系列都按时序叙述，
  篇号顺序 = 写作顺序 = 叙事推进顺序，因此这一排序同时满足「实际写作时间」
  与「知识连续性」两个要求。
- 两级切分：先按 --parts 切「部」，部内再按字数预算切「卷」。
  单卷目标 ≈ 28 万字，兼顾墨水屏渲染与连续阅读。
- 每篇降为 `##` 级标题；篇内「（一）（二）」小节保留原样（只作分隔，不进目录）。
- 目录用嵌套列表 + Obsidian 锚点链接。
- 去掉 frontmatter，只在题下保留一行写作日期。

用法：
    cd scripts
    python3 series_books.py --series cpp
    python3 series_books.py --series python --parts 3
    python3 series_books.py --series all
"""
import argparse
import json
import re
from pathlib import Path

PROJECT_ROOT = Path(__file__).parent.parent
KB_ROOT = PROJECT_ROOT.parent / "历史学习资料" / "历史学习"
SERIES_DIR = KB_ROOT / "raw" / "articles" / "茶馆杂谈" / "系列"
BOOKS_DIR = KB_ROOT / "outputs" / "books"

SERIES_NAME = {"cpp": "孤苑白首二十年", "python": "副教主倒灶"}
DEFAULT_PARTS = {"cpp": 1, "python": 3}
VOLUME_BUDGET = 210_000      # 单卷目标字数（约 650KB，兼顾墨水屏渲染）


def parse_md(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    m = re.match(r'^---\n(.*?)\n---\n(.*)$', text, re.S)
    if not m:
        raise ValueError("缺少 frontmatter: %s" % path)
    fm = {}
    for line in m.group(1).splitlines():
        if ':' in line:
            k, v = line.split(':', 1)
            fm[k.strip()] = v.strip().strip('"')
    return {"meta": fm, "body": m.group(2)}


def obsidian_anchor(text: str) -> str:
    s = re.sub(r'[^\w\u4e00-\u9fff \-]', '', text)
    return re.sub(r'\s+', '-', s.strip())


def collect(series: str) -> list[dict]:
    root = SERIES_DIR / SERIES_NAME[series]
    if not root.is_dir():
        raise SystemExit("[ERROR] 未找到系列目录: %s（先跑 series_to_md.py）" % root)
    items = []
    for p in sorted(root.rglob("*.md")):
        if p.name.startswith("_"):
            continue
        d = parse_md(p)
        fm = d["meta"]
        nraw = fm.get("number", "")
        d["num"] = int(nraw) if nraw.isdigit() else None
        d["date"] = fm.get("date", "")
        d["title"] = fm.get("title", p.stem)
        d["kind"] = "外篇" if d["title"].startswith("外篇") else "正文"
        d["src_dir"] = p.parent
        items.append(d)

    def sort_key(x):
        is_afterword = 1 if x["title"].startswith(("之后记", "后记")) else 0
        return (x["date"], is_afterword, x["num"] if x["num"] is not None else 0)
    items.sort(key=sort_key)
    return items


def chunk(items: list[dict], budget: int) -> list[list[dict]]:
    vols, cur, cur_chars = [], [], 0
    for it in items:
        if cur and cur_chars >= budget:
            vols.append(cur)
            cur, cur_chars = [], 0
        cur.append(it)
        cur_chars += len(it["body"])
    if cur:
        # 尾卷过小时并入上一卷，避免出现「卷04 = 同一个月」的碎片
        if len(vols) >= 1 and cur_chars < budget * 0.45:
            vols[-1].extend(cur)
        else:
            vols.append(cur)
    return vols


def split_parts(items: list[dict], parts: int) -> list[list[dict]]:
    """按字数均摊成 parts 部，切点落在篇边界（尽量贴近月份切换）。"""
    if parts <= 1:
        return [items]
    total = sum(len(i["body"]) for i in items)
    target = total / parts
    out, cur, cur_chars = [], [], 0
    for i, it in enumerate(items):
        remaining_parts = parts - len(out)
        if (cur and cur_chars >= target and remaining_parts > 1
                and len(items) - i >= remaining_parts * 20):
            out.append(cur)
            cur, cur_chars = [], 0
        cur.append(it)
        cur_chars += len(it["body"])
    if cur:
        out.append(cur)
    return out


def chapter_heading(it: dict) -> str:
    if it["kind"] == "外篇":
        return it["title"] if it["title"].startswith("外篇") else "外篇" + it["title"]
    if it["num"] is not None:
        name = "孤苑白首二十年" if it["meta"].get("series") == "孤苑白首二十年" else "副教主倒灶"
        return "%s（%d）" % (name, it["num"])
    return it["title"]


IMG_RE = re.compile(r'!\[[^\]]*\]\(_assets/([^)]+)\)')


def stage_assets(items: list[dict], target_dir: Path) -> None:
    """把本卷引用的图片复制到 target_dir/_assets，保持 _assets/文件名 引用可解析。"""
    needed = set()
    for it in items:
        for m in IMG_RE.finditer(it["body"]):
            needed.add(m.group(1))
    if not needed:
        return
    dst = target_dir / "_assets"
    dst.mkdir(parents=True, exist_ok=True)
    copied = 0
    for it in items:
        for m in IMG_RE.finditer(it["body"]):
            name = m.group(1)
            src = it["src_dir"] / "_assets" / name
            if not src.exists():
                continue
            target = dst / name
            if not target.exists():
                target.write_bytes(src.read_bytes())
                copied += 1
    return copied


def render_volume(title: str, items: list[dict], with_toc=True) -> str:
    out = ["# %s" % title, "",
           "*写作时段：%s 至 %s　·　%d 篇*" % (items[0]["date"], items[-1]["date"], len(items)),
           "", "---", ""]
    if with_toc:
        out += ["## 目录", ""]
        for it in items:
            h = chapter_heading(it)
            out.append("- [%s](#%s)　`%s`" % (h, obsidian_anchor(h), it["date"]))
        out += ["", "---", ""]
    for it in items:
        h = chapter_heading(it)
        out += ["## %s" % h, ""]
        out.append("> 写作日期：%s%s" % (it["date"], "　·　外篇" if it["kind"] == "外篇" else ""))
        out += ["", it["body"].strip(), "", "---", ""]
    return "\n".join(out).rstrip() + "\n"


def render_book_index(book_title: str, items: list[dict], structure: list[dict]) -> str:
    n_after = sum(1 for i in items if i["title"].startswith(("之后记", "后记")))
    n_main = sum(1 for i in items if i["kind"] == "正文" and not i["title"].startswith(("之后记", "后记")))
    n_side = sum(1 for i in items if i["kind"] == "外篇")
    chars = sum(len(i["body"]) for i in items)
    out = [
        "# %s" % book_title, "",
        "> 作者：周老师（周先生的茶馆）",
        "> 写作时段：%s 至 %s" % (items[0]["date"], items[-1]["date"]),
        "> 正文 %d 篇%s%s　·　约 %.1f 万字" % (
            n_main,
            "／外篇 %d 篇" % n_side if n_side else "",
            "／后记 1 篇" if n_after else "",
            chars / 10000),
        "> 编排：按确认后的实际写作日期为主线，兼顾叙事连续性",
        "", "---", "",
        "## 阅读说明", "",
        "本稿由资料库 PDF 逐篇转换整理，保留原文标题层级、正文与配图；"
        "每篇题下标注确认后的写作日期，日期证据见 `日期核对表`。",
        "",
        "文石 notex2 阅读建议：字号 18–20、行距 1.15，开启大纲侧栏按篇跳转。",
        "", "---", "", "## 全书目录", "",
    ]
    for part in structure:
        out += ["### %s" % part["label"], ""]
        for vol in part["volumes"]:
            out.append("- [%s（%d 篇）](%s)" % (
                vol["label"], len(vol["items"]), vol["relpath"]))
        out.append("")
    return "\n".join(out).rstrip() + "\n"


def build(series: str, parts: int) -> dict:
    items = collect(series)
    if not items:
        return {"series": series, "error": "无数据"}
    book_title = SERIES_NAME[series]
    out_root = BOOKS_DIR / book_title
    if out_root.exists():
        for p in sorted(out_root.rglob("*"), reverse=True):
            if p.is_file():
                p.unlink()
            elif p.is_dir():
                p.rmdir()

    part_groups = split_parts(items, parts)
    structure = []
    for pi, pitems in enumerate(part_groups, 1):
        label = ("第%d部　%s 至 %s" % (pi, pitems[0]["date"][:7], pitems[-1]["date"][:7])
                 if len(part_groups) > 1 else "全书")
        vol_groups = chunk(pitems, VOLUME_BUDGET)
        vol_dir = out_root if len(part_groups) == 1 else out_root / ("第%d部" % pi)
        vol_dir.mkdir(parents=True, exist_ok=True)
        vols = []
        for vi, vitems in enumerate(vol_groups, 1):
            multi = len(vol_groups) > 1 or len(part_groups) > 1
            vlabel = ("卷%02d　%s 至 %s" % (vi, vitems[0]["date"][:7], vitems[-1]["date"][:7])
                      if multi else "全本")
            fname = ("%02d_%s至%s.md" % (vi, vitems[0]["date"][:7], vitems[-1]["date"][:7])
                     if multi else "全本.md")
            title = "%s · %s" % (book_title, vlabel) if multi else book_title
            stage_assets(vitems, vol_dir)
            (vol_dir / fname).write_text(render_volume(title, vitems), encoding="utf-8")
            rel = fname if len(part_groups) == 1 else ("第%d部/%s" % (pi, fname))
            vols.append({"label": vlabel, "items": vitems, "relpath": rel, "file": vol_dir / fname})
        # 部目录（多部时）
        if len(part_groups) > 1 and len(vol_groups) > 1:
            part_toc = ["# %s · %s" % (book_title, label), "",
                        "*%s 至 %s　·　%d 篇*" % (pitems[0]["date"], pitems[-1]["date"], len(pitems)),
                        "", "---", "", "## 本部目录", ""]
            for v in vols:
                part_toc.append("- [%s（%d 篇）](%s)" % (
                    v["label"], len(v["items"]), Path(v["relpath"]).name))
            (vol_dir / "00_部目录.md").write_text("\n".join(part_toc) + "\n", encoding="utf-8")
        structure.append({"label": label, "volumes": vols, "dir": vol_dir})

    index_path = out_root / "00_总目录.md"
    index_path.write_text(render_book_index(book_title, items, structure), encoding="utf-8")

    files = [str(index_path)]
    for part in structure:
        for v in part["volumes"]:
            files.append(str(v["file"]))
        if (part["dir"] / "00_部目录.md").exists():
            files.append(str(part["dir"] / "00_部目录.md"))
    return {"series": series, "book": book_title,
            "parts": len(part_groups),
            "volumes": sum(len(p["volumes"]) for p in structure),
            "items": len(items),
            "chars": sum(len(i["body"]) for i in items),
            "files": files}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--series", choices=["cpp", "python", "all"], default="all")
    ap.add_argument("--parts", type=int, default=None)
    args = ap.parse_args()
    reps = []
    for s in (["cpp", "python"] if args.series == "all" else [args.series]):
        n = args.parts if (args.parts and args.series != "all") else DEFAULT_PARTS[s]
        r = build(s, n)
        reps.append(r)
        print(json.dumps({k: r[k] for k in ("series", "book", "parts", "volumes", "items", "chars")},
                         ensure_ascii=False, indent=1))
    rep = PROJECT_ROOT / "outputs" / "series-book" / "_book_report.json"
    rep.parent.mkdir(parents=True, exist_ok=True)
    rep.write_text(json.dumps(reps, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
