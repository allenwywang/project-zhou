#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""C++ / Python 两系列 PDF → Markdown 转换器。

与 scripts/pdf_to_md.py 的差别
- pdf_to_md.py 服务于蓝奏云 JM 系列的单篇转换，输出到知识库 JM系列/ 目录。
- 本脚本服务于「资料库 → 知识库 → 成书」这条链路的**全系列**转换：
    1. 按源 PDF 去重处理（合订卷只解析一次，再按内文标题行切回单篇）；
    2. 抽取内嵌图片为 PNG，按篇落到同级 _assets/ 目录；
    3. 套用 md_layout 的排版规则（与 JM 系列同一套，守住字符守恒门禁）；
    4. 输出 frontmatter（编号 / 写作日期 / 来源 PDF / 证据等级），
       日期取自日期主表（scripts/series_dates.py），不自行猜测。

用法：
    cd scripts
    python3 series_to_md.py --series cpp
    python3 series_to_md.py --series python
    python3 series_to_md.py --series all --limit 20      # 试跑（按源文件计）

依赖：pdfplumber / PyMuPDF（与 pdf_to_md.py 同）
"""
import argparse
import json
import re
from pathlib import Path
from typing import Optional

import fitz  # PyMuPDF
import pdfplumber

import md_layout
import series_manifest

PROJECT_ROOT = Path(__file__).parent.parent
ARCHIVE_ROOT = PROJECT_ROOT / "周老师茶馆历史文档"
KB_ROOT = PROJECT_ROOT.parent / "历史学习资料" / "历史学习"
KB_OUT_DEFAULT = KB_ROOT / "raw" / "articles" / "茶馆杂谈" / "系列"

# 合订卷内用于切篇的行首标题
CPP_SPLIT_RE = re.compile(r'^孤苑白首二十年（(\d+)）\s*$')
PY_SPLIT_RE = re.compile(r'^副教主倒灶（(\d+)）\s*$')
# 公众号抓取版 PDF 的页脚噪声
WEB_FOOTER_RE = re.compile(
    r'^(周老师的茶馆\s*<|自豪地采用WordPress|打赏作者|打赏$|赞\(\d+\)$|赞$|微海报$|'
    r'\d{4}/\d{1,2}/\d{1,2}\s+\d{1,2}:\d{2}|https://zlsdcg\.com/|'
    r'https://www\.addtoany\.com/|【黑木崖系列】.*周老师的茶馆$)')

SERIES_LABEL = {"cpp": "孤苑白首二十年", "python": "副教主倒灶", "wp": "副教主倒灶"}
DIR_OF = {"cpp": "C++学习材料", "python": "Python学习材料", "wp": "Python学习材料"}
META_PATH = PROJECT_ROOT / "data" / "series_pdf_meta.json"


# ── 日期主表 ────────────────────────────────────────────────
def load_dates() -> dict:
    import series_dates
    return series_dates.build_tables()


# ── PDF 文本抽取 ────────────────────────────────────────────
def extract_pages(pdf_path: Path) -> list[str]:
    """双引擎抽取，返回逐页文本（取更长的一侧）。"""
    pl_pages = []
    with pdfplumber.open(str(pdf_path)) as pdf:
        for page in pdf.pages:
            pl_pages.append(page.extract_text() or "")
    doc = fitz.open(str(pdf_path))
    fitz_pages = [page.get_text() for page in doc]
    doc.close()
    out = []
    for i in range(max(len(pl_pages), len(fitz_pages))):
        pl = pl_pages[i] if i < len(pl_pages) else ""
        fz = fitz_pages[i] if i < len(fitz_pages) else ""
        out.append(fz if len(fz.strip()) > len(pl.strip()) * 1.2 else pl)
    return out


LABEL_RE = re.compile(r'^\s*(前文见|往期回顾|往期精选|推荐阅读|相关阅读|延伸阅读)[：:]?\s*$')
# 明确的推广/防失联话术（不碰正文里讨论「公众号」本身的句子）
PROMO_RE = re.compile(r'防失联|请关注备用号|请关注酒馆|^前文参考公众号')
CJK_RE = re.compile(r'[\u4e00-\u9fff]')
# 行内 URL：停在「两位数字+月」或第一个汉字前，避免吃掉后文的日期/句子
INLINE_URL_RE = re.compile(
    r'https?://[A-Za-z0-9./?=&_%\-:+~#]*?(?=(?:\d{1,2}月)|[\u4e00-\u9fff])')


def _is_url_fragment(s: str) -> bool:
    """URL 折行后的纯碎片行（不含正文）。"""
    if s.startswith("__biz=") or s.startswith("&"):
        return True
    if re.match(r'^[?&](mid|idx|sn|chksm|scene)=', s):
        return True
    if CJK_RE.search(s):
        return False
    if s.endswith(">"):
        return True
    if re.fullmatch(r'[A-Za-z0-9+/=_&%#.\-]+', s) and ("=" in s or "&" in s):
        return True
    return False


def _is_title_link(s: str) -> bool:
    return "< https://" in s or "<https://" in s


def _drop_link_blocks(lines: list[str]) -> list[str]:
    """整块删掉「前文见：/往期回顾」+ 往期链接列表。"""
    out, i = [], 0
    while i < len(lines):
        s = lines[i].strip()
        if LABEL_RE.match(s):
            j = i + 1
            while j < len(lines):
                t = lines[j].strip()
                if not t or _is_title_link(t) or _is_url_fragment(t):
                    j += 1
                    continue
                break
            i = j
            continue
        out.append(lines[i])
        i += 1
    return out


def strip_web_noise(lines: list[str]) -> list[str]:
    out = []
    for l in _drop_link_blocks(lines):
        s = l.strip()
        if not s:
            out.append(l)
            continue
        if WEB_FOOTER_RE.match(s):
            continue
        if PROMO_RE.search(s):
            continue
        # 自家生成 PDF 的版式标记，回读时丢弃
        if re.fullmatch(r'写作日期：\d{4}-\d{2}-\d{2}', s):
            continue
        if re.fullmatch(r'原文配图（第\s*\d+\s*页）', s):
            continue
        if re.fullmatch(r'\d+\s*/\s*\d+', s):
            continue
        if re.match(r'^\d+/\d+$', s):
            continue
        # 互动条：仅由「打赏 / 赞 / 微海报 / 作者 / 数字 / 括号」构成
        if len(s) <= 24 and re.fullmatch(r'[<>\s（()）\d打赏赞微海报作者]+', s):
            continue
        # 「标题 < https://...」：纯往期标题丢弃；正文内嵌引用保留链接前文字
        if _is_title_link(s):
            prefix = s.split("<", 1)[0].strip()
            if prefix and re.search(r'[，。！？；]', prefix):
                out.append(prefix)
            continue
        # 「...wechat_redirect> 正文」：只留 > 之后的正文
        if "redirect>" in s:
            tail = s.split("redirect>", 1)[1].lstrip("> ").strip()
            if tail:
                out.append(tail)
            continue
        # 纯 URL 碎片直接丢
        if _is_url_fragment(s) or s.startswith(("http://", "https://")):
            continue
        # 行内 URL（含正文）：只删链接，保留句子
        if "http" in s:
            cleaned = INLINE_URL_RE.sub("", s)
            cleaned = re.sub(r'[<\s]+$', '', cleaned).strip()
            if cleaned:
                out.append(cleaned)
            continue
        # 篇内重复的系列标题行
        if re.fullmatch(r'(副教主倒灶|孤苑白首二十年)（\d+）', s):
            continue
        out.append(l)
    return out


def split_compendium(pages: list[str], split_re: re.Pattern) -> list[tuple[int, list[str], set[int]]]:
    """合订卷按行首标题切分 → [(篇号, 物理行, 涉及页索引集合)]。"""
    chunks = []
    cur_num, cur, cur_pages = None, [], set()
    for pno, page in enumerate(pages):
        for raw in page.splitlines():
            m = split_re.match(raw.strip())
            if m:
                if cur_num is not None:
                    chunks.append((cur_num, cur, cur_pages))
                cur_num, cur, cur_pages = int(m.group(1)), [], {pno}
                continue
            if cur_num is not None:
                cur.append(raw)
                cur_pages.add(pno)
    if cur_num is not None:
        chunks.append((cur_num, cur, cur_pages))
    return chunks


# ── 图片抽取 ────────────────────────────────────────────────
def extract_images(pdf_path: Path, out_dir: Path, stem: str,
                   page_filter=None) -> list[str]:
    out_dir.mkdir(parents=True, exist_ok=True)
    doc = fitz.open(str(pdf_path))
    names, seen = [], set()
    for pno, page in enumerate(doc):
        if page_filter is not None and pno not in page_filter:
            continue
        for idx, img in enumerate(page.get_images(full=True)):
            xref = img[0]
            if xref in seen:
                continue
            seen.add(xref)
            try:
                pix = fitz.Pixmap(doc, xref)
                # 跳过页眉图标、emoji、分隔线等装饰性小图（内容图不会这么小）
                if pix.width < 80 or pix.height < 80:
                    continue
                if pix.n - pix.alpha >= 4:
                    pix = fitz.Pixmap(fitz.csRGB, pix)
                name = "%s_p%02d_%02d.png" % (stem, pno + 1, idx + 1)
                pix.save(str(out_dir / name))
                names.append(name)
            except Exception:
                continue
    doc.close()
    return names


# ── 单篇 → Markdown ─────────────────────────────────────────
def display_title(series: str, num: Optional[int]) -> str:
    if series == "cpp":
        return "孤苑白首二十年（%s）" % num if isinstance(num, int) else str(num)
    if series == "wp":
        return "外篇%s" % num
    return "副教主倒灶（%s）" % num


def build_markdown(series: str, num, lines: list[str], info: dict,
                   source_pdf: str, images: list[str], assets_rel: str,
                   title: Optional[str] = None) -> str:
    title = title or display_title(series, num)

    # lines 可能是「整页文本」列表（单篇）或「逐行」列表（合订卷拆篇），
    # 统一摊平成行，否则页首时间戳会命中页脚正则导致整页被丢。
    flat = []
    for chunk in lines:
        flat.extend(chunk.splitlines())
    body = []
    for l in flat:
        s = l.strip()
        if not s:
            body.append(l)
            continue
        if s in (title, title.replace('（', '(').replace('）', ')')):
            continue
        if s == "🍵" or s.startswith("【黑木崖系列】"):
            continue
        body.append(l)
    body = strip_web_noise(body)

    # 显式给出 H1，避免首行 emoji / 系列名被 md_layout 当成标题
    raw = "# " + title + "\n\n" + "\n".join(body)
    formatted, report = md_layout.layout(raw, title)
    if not report["ok"]:
        raise RuntimeError("[LAYOUT-FAIL] %s: %s" % (title, "; ".join(report["reasons"])))

    if images:
        refs = [""] + ["![%s 图%d](%s/%s)" % (title, i + 1, assets_rel, nm)
                       for i, nm in enumerate(images)]
        formatted = formatted.rstrip() + "\n" + "\n".join(refs) + "\n"

    fm = [
        "---",
        'title: "%s"' % title,
        'series: "%s"' % SERIES_LABEL[series],
        'number: %s' % (num if isinstance(num, int) else '""'),
        'date: "%s"' % info["date"],
        'date_basis: "%s"' % info["src"],
        'pdf_created: "%s"' % (info.get("cd") or ""),
        'source_pdf: "%s"' % source_pdf,
        'layout_rule: "%s"' % md_layout.RULE_VERSION,
        "---",
        "",
    ]
    return "\n".join(fm) + formatted


def out_dir_for(series: str, date: str) -> Path:
    base = KB_OUT_DEFAULT / SERIES_LABEL[series]
    return base / date[:4]


# ── 源文件去重处理 ──────────────────────────────────────────
def build_units(series: str, dates: dict) -> list[dict]:
    """把日期主表转成「按源 PDF 去重」的处理单元。

    返回 [{'file': 源文件名, 'kind': 'single'|'compendium', 'nums': [...],
           'side': bool}]
    """
    if series == "cpp":
        table, prefix = dates["cpp"], "C++"
        # 正文数字键 + 外篇/之后记 字符串键
        file_to_nums = {}
        for key, info in table.items():
            f = info.get("file")
            if not f:
                continue
            file_to_nums.setdefault(f, []).append(key)
        units = []
        for f, keys in file_to_nums.items():
            numeric = [int(k) for k in keys if k.isdigit()]
            others = [k for k in keys if not k.isdigit()]
            if "（2-38）" in f:
                units.append({"file": f, "kind": "compendium",
                              "nums": sorted(numeric), "side": False, "series": "cpp"})
            elif numeric:
                units.append({"file": f, "kind": "single",
                              "nums": [numeric[0]], "side": False, "series": "cpp"})
            else:
                for k in others:
                    units.append({"file": f, "kind": "single",
                                  "nums": [k], "side": True, "series": "cpp"})
        return units
    else:
        table = dates["python"] if series == "python" else {}
        ftab = dates["wp"]
        units = []
        # 正文
        file_to_nums = {}
        for key, info in table.items():
            f = info.get("file")
            if f:
                file_to_nums.setdefault(f, []).append(int(key))
        for f, nums in file_to_nums.items():
            if "22-32" in f:
                units.append({"file": f, "kind": "compendium",
                              "nums": sorted(nums), "side": False, "series": "python"})
            else:
                units.append({"file": f, "kind": "single",
                              "nums": [min(nums)], "side": False, "series": "python"})
        # 外篇
        for key, info in ftab.items():
            f = info.get("file")
            if not f:
                continue
            units.append({"file": f, "kind": "single",
                          "nums": [int(key)], "side": True, "series": "wp"})
        return units


def _md_ok(series: str, nums, dates: dict) -> bool:
    """代表篇 MD 存在且排版规则版本一致，即视为无需重转。"""
    for num in nums:
        info = _lookup(dates, series, num)
        if not info:
            continue
        title = display_title(series, num)
        f = (KB_OUT_DEFAULT / SERIES_LABEL[series] / info["date"][:4] /
             ("%s_%s.md" % (info["date"], title)))
        if not f.exists():
            continue
        head = f.read_text(encoding="utf-8")[:600]
        m = re.search(r'^layout_rule:\s*"([^"]+)"', head, re.M)
        return bool(m and m.group(1) == md_layout.RULE_VERSION)
    return False


def _md_exists(series: str, nums, dates: dict) -> bool:
    """该单元至少产出一篇 MD 即视为已转换。"""
    for num in nums:
        info = _lookup(dates, series, num)
        if not info:
            continue
        title = display_title(series, num)
        if (KB_OUT_DEFAULT / SERIES_LABEL[series] / info["date"][:4] /
                ("%s_%s.md" % (info["date"], title))).exists():
            return True
    return False


def convert(series: str, limit: Optional[int] = None,
            incremental: bool = False, source_dir: Optional[Path] = None) -> dict:
    dates = load_dates()
    src_dir = (source_dir / DIR_OF[series]) if source_dir else (ARCHIVE_ROOT / DIR_OF[series])
    units = build_units(series, dates)
    stats = {"units": len(units), "processed": 0, "ok": 0,
             "failed": 0, "skipped": 0, "skipped_unchanged": 0}
    errors = []
    manifest = series_manifest.load()
    meta = json.loads(META_PATH.read_text(encoding="utf-8")) if META_PATH.exists() else {}

    for unit in units:
        if limit and stats["processed"] >= limit:
            break
        stats["processed"] += 1
        pdf_path = src_dir / unit["file"]
        if not pdf_path.exists():
            stats["failed"] += 1
            errors.append((unit["file"], "源文件缺失"))
            continue
        rel = "%s/%s" % (DIR_OF[series], unit["file"])
        if incremental and _md_ok(unit["series"], unit["nums"], dates):
            stats["skipped_unchanged"] += 1
            continue
        try:
            pages = extract_pages(pdf_path)
            if unit["kind"] == "compendium":
                split_re = CPP_SPLIT_RE if series == "cpp" else PY_SPLIT_RE
                chunks = split_compendium(pages, split_re)
                for cnum, lines, page_idx in chunks:
                    _write_one(unit["series"], cnum, lines, dates, unit["file"], pdf_path,
                               stats, errors, unit["side"], page_idx)
            else:
                _write_one(unit["series"], unit["nums"][0], pages, dates, unit["file"],
                           pdf_path, stats, errors, unit["side"], None)
            manifest["sources"][rel] = series_manifest.file_hash(pdf_path)
            meta[rel] = len(pages)
        except Exception as e:
            stats["failed"] += 1
            errors.append((unit["file"], str(e)))
    series_manifest.save(manifest)
    META_PATH.parent.mkdir(parents=True, exist_ok=True)
    META_PATH.write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
    return {"stats": stats, "errors": errors}


def _lookup(dates: dict, series: str, num):
    if series == "cpp":
        return dates["cpp"].get(str(num))
    if series == "wp":
        return dates["wp"].get(str(num))
    return dates["python"].get(str(num))


def _write_one(series, num, lines, dates, pdf_name, pdf_path,
               stats, errors, side=False, page_idx=None):
    info = _lookup(dates, series, num)
    if not info:
        stats["skipped"] += 1
        return
    date = info["date"]
    out_dir = out_dir_for(series, date)
    out_dir.mkdir(parents=True, exist_ok=True)
    title = display_title(series, num)
    stem = "%s_%s" % (date, title)
    images = extract_images(pdf_path, out_dir / "_assets", stem, page_filter=page_idx)
    try:
        md = build_markdown(series, num, lines,
                            {"date": date, "src": info["src"], "cd": info.get("cd")},
                            pdf_name, images, "_assets", title=title)
    except Exception as e:
        stats["failed"] += 1
        errors.append((title, str(e)))
        return
    (out_dir / (stem + ".md")).write_text(md, encoding="utf-8")
    stats["ok"] += 1


def main():
    ap = argparse.ArgumentParser(description="C++/Python 两系列 PDF → Markdown")
    ap.add_argument("--series", choices=["cpp", "python", "wp", "all"], default="all")
    ap.add_argument("--limit", type=int, default=None, help="试跑：最多处理多少个源 PDF")
    ap.add_argument("--incremental", action="store_true",
                    help="已有合格 Markdown 的源 PDF 直接跳过")
    ap.add_argument("--source-dir", type=Path, default=None,
                    help="源 PDF 根目录（默认资料库；重建时可指向备份）")
    args = ap.parse_args()

    dates = load_dates()
    print("日期主表: C++ %d 条 / Python 正文 %d 条 / 外篇 %d 条"
          % (len(dates["cpp"]), len(dates["python"]), len(dates["wp"])))
    results = {}
    run = ["cpp", "python", "wp"] if args.series == "all" else [args.series]
    for s in run:
        print("\n=== %s %s ===" % (s, SERIES_LABEL[s]))
        r = convert(s, args.limit, args.incremental, args.source_dir)
        results[s] = r
        st = r["stats"]
        print("  源文件 %d / 处理 %d / 成篇 %d / 失败 %d / 跳过 %d / 未变跳过 %d"
              % (st["units"], st["processed"], st["ok"], st["failed"], st["skipped"],
                 st.get("skipped_unchanged", 0)))
        for e in r["errors"][:15]:
            print("   [FAIL]", e)
        if len(r["errors"]) > 15:
            print("   ... 共", len(r["errors"]), "条失败")

    rep = PROJECT_ROOT / "outputs" / "series-book" / "_convert_report.json"
    rep.parent.mkdir(parents=True, exist_ok=True)
    rep.write_text(json.dumps(results, ensure_ascii=False, indent=1), encoding="utf-8")
    print("\n报告:", rep)


if __name__ == "__main__":
    main()
