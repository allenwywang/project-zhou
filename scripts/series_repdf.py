#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""用清洗后的纯文字 Markdown 反刷资料库中对应的 PDF。

流程
1. 依据日期主表建立「源 PDF → 该 PDF 覆盖的文章列表」；
2. 原始件保护（登记式，见下）；
3. 用 PyMuPDF Story 把每篇文章的纯文字正文排成 A4 PDF（含配图）；
4. 合订卷（`（2-38）`、`22-32`）按原有篇序合并成一个 PDF；
5. 逐篇校验（正文指纹、字数比），全部通过后才覆盖原文件；
6. 未被日期主表引用的 PDF（重复件）保持原样并单独报告。

原始件保护（2026-12-03 起）：
- `data/series_pdf_originals.json` 登记 rel → {sha1, src}；
- 初始化：从既有 `data/series_pdf_backup_*/` 时间戳目录读取（存量 1478 件的
  原始件留底在这些目录，不重复复制）；
- 覆盖前：未登记的 rel 先把当前文件复制到 `data/series_pdf_originals/<rel>`
  并记 sha1（新同步进来的 PDF 原件由此留底）；已登记直接覆盖，不重复备份。
- 即便 `--no-backup`（series_update.py 例行参数），登记式保护仍然生效。

用法：
    cd scripts
    python3 series_repdf.py --dry-run          # 只生成到 staging 并校验
    python3 series_repdf.py --apply            # 保护后覆盖资料库
"""
import argparse
import hashlib
import html
import json
import re
import shutil
import sys
import time
from pathlib import Path

import fitz  # PyMuPDF

import series_dates
import series_manifest

PROJECT_ROOT = Path(__file__).parent.parent
ARCHIVE = PROJECT_ROOT / "周老师茶馆历史文档"
KB_ROOT = PROJECT_ROOT.parent / "历史学习资料" / "历史学习"
SERIES_DIR = KB_ROOT / "raw" / "articles" / "茶馆杂谈" / "系列"
BACKUP_ROOT = PROJECT_ROOT / "data"
ORIGINALS_ROOT = PROJECT_ROOT / "data" / "series_pdf_originals"
ORIGINALS_JSON = PROJECT_ROOT / "data" / "series_pdf_originals.json"

SERIES_LABEL = {"cpp": "孤苑白首二十年", "python": "副教主倒灶", "wp": "副教主倒灶"}
DIR_OF = {"cpp": "C++学习材料", "python": "Python学习材料", "wp": "Python学习材料"}

CSS = """
* { font-family: sans-serif; }
body { font-size: 10.8pt; line-height: 1.72; }
h1 { font-size: 15pt; text-align: center; margin: 0 0 0.5em 0; }
p { text-indent: 2em; margin: 0 0 0.5em 0; text-align: justify; }
p.meta { text-indent: 0; color: #666; font-size: 9pt; text-align: center; margin-bottom: 1.4em; }
p.sec { text-indent: 0; margin: 1em 0 0.5em 0; font-weight: bold; }
blockquote { margin: 0.5em 1.5em; color: #333; }
blockquote p { text-indent: 0; }
hr { border: 0; border-top: 1px solid #ccc; margin: 1em 0; }
"""

IMG_LINE = re.compile(r'^\s*!\[[^\]]*\]\([^)]*\)\s*$')
HEAD_RE = re.compile(r'^(#{1,6})\s+(.*)$')


def html_escape(s: str) -> str:
    return html.escape(s, quote=False)


def md_body_to_html(md: str) -> str:
    """Markdown 正文 → HTML（纯文字：跳过图片）。"""
    m = re.match(r'^---\n.*?\n---\n(.*)$', md, re.S)
    body = m.group(1) if m else md
    out, para = [], []

    def flush():
        if para:
            out.append("<p>%s</p>" % html_escape("".join(para)))
            para.clear()

    for raw in body.splitlines():
        s = raw.strip()
        if not s:
            flush()
            continue
        if IMG_LINE.match(s):
            continue
        hm = HEAD_RE.match(s)
        if hm:
            flush()
            level = len(hm.group(1))
            if level == 1:
                # 篇名已由 make_pdf 单独输出，正文里的 H1 跳过，避免重复
                continue
            text = hm.group(2).strip()
            tag = "h2" if level == 2 else "h3"
            out.append("<%s>%s</%s>" % (tag, html_escape(text), tag))
            continue
        if re.fullmatch(r'-{3,}', s):
            flush()
            out.append("<hr/>")
            continue
        if s.startswith(">"):
            flush()
            out.append("<blockquote><p>%s</p></blockquote>" %
                       html_escape(s.lstrip(">").strip()))
            continue
        if re.fullmatch(r'（[第零一二三四五六七八九十百千]+）', s):
            flush()
            out.append('<p class="sec">%s</p>' % html_escape(s))
            continue
        para.append(s)
    flush()
    return "\n".join(out)


def article_path(series: str, key: str, date: str) -> Path:
    book = SERIES_LABEL[series]
    if series == "cpp":
        title = "孤苑白首二十年（%s）" % key if key.isdigit() else key
    elif series == "wp":
        title = "外篇%s" % key
    else:
        title = "副教主倒灶（%s）" % key
    return SERIES_DIR / book / date[:4] / ("%s_%s.md" % (date, title))


def build_file_map(tables: dict) -> dict:
    """{源PDF文件名: [(series, key, date), ...]}，按篇序排列。"""
    groups = {}
    for series in ("cpp", "python", "wp"):
        for key, info in tables[series].items():
            f = info.get("file")
            if f:
                groups.setdefault(f, []).append((series, key, info["date"]))

    def sort_key(item):
        series, key, date = item
        if series == "cpp":
            order = 0
            idx = int(key) if key.isdigit() else (10**6 if key == "之后记" else 500000 + int(re.sub(r'\D', '', key) or 0))
        elif series == "wp":
            order, idx = 1, int(key)
        else:
            order, idx = 0, int(key)
        return (date, order, idx)

    for f in groups:
        groups[f].sort(key=sort_key)
    return groups


def resolve_articles(articles):
    """过滤掉知识库里确实不存在的篇（源缺失），返回可用列表与缺失键。"""
    ok, missing = [], []
    for item in articles:
        series, key, date = item
        if article_path(series, key, date).exists():
            ok.append(item)
        else:
            missing.append(item)
    return ok, missing


PAGE_W, PAGE_H = 595.0, 842.0          # A4
ML, MT, MR, MB = 56.0, 56.0, 56.0, 72.0
BODY_SIZE, BODY_LH = 11.0, 1.72
FONT = "china-s"                        # 内建 CJK 字体，ASCII 不产生连字


def _images_from_md(md: str, md_dir: Path) -> list[tuple[int, Path]]:
    """返回 [(原PDF页号, 图片路径)]，按页号排序。"""
    out = []
    for m in re.finditer(r'!\[[^\]]*\]\(_assets/([^)]+)\)', md):
        name = m.group(1)
        pm = re.search(r'_p(\d+)_\d+\.png$', name)
        page = int(pm.group(1)) if pm else 0
        path = md_dir / "_assets" / name
        if path.exists():
            out.append((page, path))
    out.sort(key=lambda x: x[0])
    return out


def _blocks_from_md(md: str) -> list[tuple[str, str]]:
    """Markdown 正文 → [(kind, text)]，kind: meta/h2/h3/sec/para。"""
    m = re.match(r'^---\n.*?\n---\n(.*)$', md, re.S)
    body = m.group(1) if m else md
    blocks, para = [], []

    def flush():
        if para:
            text = "".join(para)
            # 长段落按句切块，避免单块超过一页
            buf = ""
            for sent in re.split(r'(?<=[。！？；])', text):
                if len(buf) + len(sent) > 900 and buf:
                    blocks.append(("para", buf)); buf = ""
                buf += sent
            if buf:
                blocks.append(("para", buf))
            para.clear()

    for raw in body.splitlines():
        t = raw.strip()
        if not t:
            flush(); continue
        if IMG_LINE.match(t):
            continue
        hm = HEAD_RE.match(t)
        if hm:
            flush()
            level = len(hm.group(1))
            if level == 1:
                continue                    # 篇名单独输出
            blocks.append(("h2" if level == 2 else "h3", hm.group(2).strip()))
            continue
        if re.fullmatch(r'-{3,}', t):
            flush(); blocks.append(("hr", "")); continue
        if t.startswith(">"):
            flush()
            body_txt = t.lstrip(">").strip()
            if body_txt.startswith("写作日期"):
                blocks.append(("meta", body_txt))
            else:
                blocks.append(("para", body_txt))
            continue
        if re.fullmatch(r'（[第零一二三四五六七八九十百千]+）', t):
            flush(); blocks.append(("sec", t)); continue
        para.append(t)
    flush()
    return blocks


def make_pdf(articles: list[tuple[str, str, str]], out_path: Path,
             pages_total: int = 0, is_compendium: bool = False) -> dict:
    doc = fitz.open()
    page = doc.new_page(width=PAGE_W, height=PAGE_H)
    y = MT
    titles = []

    def new_page():
        nonlocal page, y
        page = doc.new_page(width=PAGE_W, height=PAGE_H)
        y = MT

    def place_image(img_path: Path, page_no: int):
        nonlocal y
        if PAGE_H - MB - y < 80:
            new_page()
        try:
            pix = fitz.Pixmap(str(img_path))
            iw, ih = pix.width, pix.height
            pix = None
        except Exception:
            return
        maxw, maxh = PAGE_W - ML - MR, PAGE_H - MB - y - 26
        scale = min(1.0, maxw / iw, maxh / ih) if ih else 1.0
        dw, dh = iw * scale, ih * scale
        rect = fitz.Rect((PAGE_W - dw) / 2, y, (PAGE_W + dw) / 2, y + dh)
        try:
            page.insert_image(rect, filename=str(img_path), keep_proportion=True)
        except Exception:
            return
        y += dh + 4
        if page_no:
            place("原文配图（第 %d 页）" % page_no, 8.5, 1, 1.3, color=0.45)
        y += 8

    def place(text, size, align, lh, color=0):
        nonlocal y
        if not text:
            return True
        if PAGE_H - MB - y < 14:
            return False
        rect = fitz.Rect(ML, y, PAGE_W - MR, PAGE_H - MB)
        rc = page.insert_textbox(rect, text, fontname=FONT, fontsize=size,
                                 lineheight=lh, align=align, color=color)
        if rc >= 0:
            y = rect.y1 - rc
            return True
        return False

    for idx, (series, key, date) in enumerate(articles):
        p = article_path(series, key, date)
        md = p.read_text(encoding="utf-8")
        m = re.search(r'^title: "([^"]+)"', md, re.M)
        title = m.group(1) if m else p.stem
        titles.append(title)
        if idx:
            new_page()
        # 篇名
        while not place(title, 16.0, 1, 1.45):
            new_page()
        y += 4
        place("写作日期：%s" % date, 9.0, 1, 1.4, color=0.35)
        y += 8
        blocks = _blocks_from_md(md)
        images = _images_from_md(md, article_path(series, key, date).parent)
        # 单篇按页比例插入；合订卷拆出的篇放文末（页号是整卷绝对页，比例会失真）
        ins = {}
        if images:
            if is_compendium or not pages_total:
                ins[len(blocks)] = images
            else:
                for pg, path in images:
                    ratio = min(0.95, max(0.03, (pg - 0.5) / pages_total))
                    idx = int(round(ratio * len(blocks)))
                    ins.setdefault(idx, []).append((pg, path))
        for bi, (kind, text) in enumerate(blocks):
            for pg, path in ins.get(bi, []):
                place_image(path, pg)
            if kind == "hr":
                page.draw_line((ML + 120, y + 6), (PAGE_W - MR - 120, y + 6),
                               color=0.7, width=0.6)
                y += 18
                continue
            if kind == "meta":
                continue                    # 已单独输出写作日期
            if kind == "h2":
                y += 6
                while not place(text, 13.5, 0, 1.5):
                    new_page()
                y += 4
                continue
            if kind == "h3":
                y += 4
                while not place(text, 12.0, 0, 1.5):
                    new_page()
                continue
            if kind == "sec":
                y += 4
                while not place(text, 11.5, 0, 1.6):
                    new_page()
                y += 2
                continue
            # 正文：首行缩进两个全角空格；单块超一页时对半拆
            def place_para(txt):
                nonlocal y
                if not txt:
                    return
                if place("　　" + txt, BODY_SIZE, 0, BODY_LH):
                    y += 2
                    return
                if y > MT + 1:
                    new_page()
                    place_para(txt)
                    return
                mid = len(txt) // 2
                place_para(txt[:mid])
                new_page()
                place_para(txt[mid:])
            place_para(text)
        for pg, path in ins.get(len(blocks), []):
            place_image(path, pg)

    total = len(doc)
    for i, pg in enumerate(doc, 1):
        pg.insert_text((PAGE_W / 2 - 10, PAGE_H - 32), "%d / %d" % (i, total),
                       fontsize=9, fontname="helv", color=0.35)
    doc.set_metadata({"title": titles[0] if len(titles) == 1 else titles[0] + " 等",
                      "author": "周老师", "producer": "series_repdf.py"})
    doc.save(str(out_path), deflate=True)
    doc.close()
    return {"pages": total, "titles": titles}


def norm(s: str) -> str:
    # 字体把中文省略号渲染成 U+22EF，统一回 U+2026 再比对
    s = s.replace("\u22ef", "\u2026").replace("\u2025", "\u2026")
    return re.sub(r'\s+', '', s)


def _sha1_of(path: Path) -> str:
    h = hashlib.sha1()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def init_originals_registry() -> dict:
    """登记表初始化：优先读 series_pdf_originals.json；
    不存在则从既有 series_pdf_backup_* 时间戳目录生成（存量原始件留底处，
    只登记哈希与来源，不重复复制 335MB）。"""
    if ORIGINALS_JSON.exists():
        return json.loads(ORIGINALS_JSON.read_text(encoding="utf-8"))
    reg: dict = {}
    for bdir in sorted(BACKUP_ROOT.glob("series_pdf_backup_*")):
        for p in bdir.rglob("*.pdf"):
            rel = p.relative_to(bdir).as_posix()
            reg[rel] = {"sha1": _sha1_of(p), "src": str(bdir)}
    if reg:
        save_originals(reg)
        print("原始件登记表初始化：%d 项 ← %s" % (len(reg), bdir))
    return reg


def save_originals(reg: dict) -> None:
    ORIGINALS_JSON.write_text(
        json.dumps(reg, ensure_ascii=False, indent=1, sort_keys=True),
        encoding="utf-8")


def ensure_original_backup(rel: str, current: Path, reg: dict) -> str:
    """覆盖前调用：未登记的 rel 把当前文件留底到 data/series_pdf_originals/<rel>。
    返回 'registered' / 'backed_up'。"""
    if rel in reg:
        return "registered"
    dst = ORIGINALS_ROOT / rel
    if not dst.exists():
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(current, dst)
        reg[rel] = {"sha1": _sha1_of(dst), "src": "originals"}
        return "backed_up"
    reg[rel] = {"sha1": _sha1_of(dst), "src": "originals"}
    return "registered"


def verify(out_path: Path, articles: list[tuple[str, str, str]]) -> tuple[bool, str]:
    exp_lines = []
    for series, key, date in articles:
        p = article_path(series, key, date)
        md = p.read_text(encoding="utf-8")
        body = re.sub(r'^---\n.*?\n---\n', '', md, flags=re.S)
        for l in body.splitlines():
            t = l.strip()
            if not t or IMG_LINE.match(t):
                continue
            if t.startswith("# ") or t.startswith("> 写作日期"):
                continue
            exp_lines.append(t)
    exp = norm("".join(exp_lines))
    doc = fitz.open(str(out_path))
    raw = "".join(pg.get_text() for pg in doc)
    doc.close()
    # 页码独占一行，先按行删掉，避免与后文数字粘连
    raw = re.sub(r'(?m)^\s*\d+\s*/\s*\d+\s*$', '', raw)
    raw = re.sub(r'原文配图（第\s*\d+\s*页）', '', raw)
    got = norm(raw)
    if not got:
        return False, "抽取文本为空"
    # 抽 3 条最长正文做指纹（避开标题/页码/元信息）
    samples = sorted({l for l in exp_lines if len(l) >= 30}, key=len, reverse=True)[:3]
    for smp in samples:
        if norm(smp)[:50] not in got:
            return False, "正文指纹缺失: %s" % smp[:30]
    if abs(len(got) - len(exp)) > max(120, len(exp) * 0.05):
        return False, "字数偏差 exp=%d got=%d" % (len(exp), len(got))
    return True, "ok exp=%d got=%d" % (len(exp), len(got))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true", help="备份后覆盖资料库")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--limit", type=int, default=None)
    ap.add_argument("--no-backup", action="store_true",
                    help="跳过备份（已有原始备份时使用）")
    ap.add_argument("--incremental", action="store_true",
                    help="只重排内容有变化的 PDF")
    args = ap.parse_args()
    if not args.apply and not args.dry_run:
        args.dry_run = True

    tables = series_dates.build_tables()
    fmap = build_file_map(tables)
    meta_path = PROJECT_ROOT / "data" / "series_pdf_meta.json"
    page_meta = json.loads(meta_path.read_text(encoding="utf-8")) if meta_path.exists() else {}
    print("待反刷 PDF:", len(fmap))

    staging = PROJECT_ROOT / "data" / "_repdf_staging"
    if staging.exists():
        shutil.rmtree(staging)
    staging.mkdir(parents=True)

    # 备份
    backup = None
    if args.apply and not args.no_backup:
        ts = time.strftime("%Y%m%d_%H%M%S")
        backup = BACKUP_ROOT / ("series_pdf_backup_" + ts)
        print("备份原始 PDF →", backup)
        for d in ("C++学习材料", "Python学习材料"):
            shutil.copytree(ARCHIVE / d, backup / d)
        print("备份完成")

    ok = fail = 0
    errors = []
    manifest = series_manifest.load()
    skipped_unchanged = 0
    for i, fname in enumerate(sorted(fmap), 1):
        if args.limit and i > args.limit:
            break
        series = fmap[fname][0][0]
        src = ARCHIVE / DIR_OF[series] / fname
        if not src.exists():
            errors.append((fname, "源缺失"))
            fail += 1
            continue
        out = staging / DIR_OF[series] / fname
        out.parent.mkdir(parents=True, exist_ok=True)
        rel = "%s/%s" % (DIR_OF[series], fname)
        try:
            arts, missing = resolve_articles(fmap[fname])
            if not arts:
                errors.append((fname, "全部篇目缺失: %s" % missing))
                fail += 1
                continue
            pages_total = page_meta.get(rel, 0)
            is_comp = ("（2-38）" in fname) or ("22-32" in fname)
            sig_parts = [pages_total, int(is_comp)]
            for srs, key, dt in arts:
                md = article_path(srs, key, dt).read_text(encoding="utf-8")
                imgs = sorted(re.findall(r'_assets/([^)]+\.png)', md))
                sig_parts.extend([md, *imgs])
            sig = series_manifest.text_hash(sig_parts)
            if (args.incremental and manifest["pdfs"].get(rel) == sig
                    and (ARCHIVE / rel).exists()):
                skipped_unchanged += 1
                continue
            info = make_pdf(arts, out, pages_total, is_comp)
            good, msg = verify(out, arts)
            if not good:
                errors.append((fname, msg))
                fail += 1
                continue
            manifest["pdfs"][rel] = sig
            ok += 1
            if i % 100 == 0:
                print("  [%d/%d] %s 页=%d" % (i, len(fmap), fname, info["pages"]))
        except Exception as e:
            errors.append((fname, repr(e)))
            fail += 1

    series_manifest.save(manifest)
    print("\n生成完成: 成功 %d / 失败 %d / 未变跳过 %d"
          % (ok, fail, skipped_unchanged))
    for e in errors[:20]:
        print("  [FAIL]", e)

    if args.apply and fail == 0:
        originals = init_originals_registry()
        moved = backed = 0
        for p in staging.rglob("*.pdf"):
            rel = p.relative_to(staging).as_posix()
            dst = ARCHIVE / rel
            status = ensure_original_backup(rel, dst, originals)
            backed += status == "backed_up"
            tmp = dst.with_suffix(".pdf.new")
            shutil.copy2(p, tmp)
            tmp.replace(dst)
            moved += 1
        save_originals(originals)
        if backed:
            print("新原始件已留底 → %s（%d 个）" % (ORIGINALS_ROOT, backed))
        print("已覆盖资料库 PDF:", moved)
    elif args.apply and fail:
        print("存在失败项，未覆盖资料库（staging 保留于 %s）" % staging)
    else:
        print("dry-run：产物在 %s，未改动资料库" % staging)

    rep = PROJECT_ROOT / "outputs" / "series-book" / "_repdf_report.json"
    rep.parent.mkdir(parents=True, exist_ok=True)
    rep.write_text(json.dumps({"ok": ok, "fail": fail, "errors": errors[:100],
                               "backup": str(backup) if backup else None,
                               "applied": bool(args.apply and fail == 0)},
                              ensure_ascii=False, indent=1), encoding="utf-8")
    print("报告:", rep)


if __name__ == "__main__":
    main()
