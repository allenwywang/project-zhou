#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把 outputs/books 下的书稿 Markdown 打包成 EPUB 3（适配文石 notex2）。

为什么用 EPUB
- 文石自带 NeoReader 原生支持 EPUB，可重排：改字号、行距、页边距都不破版；
- 目录（NCX/nav）能直接映射到设备侧边栏，按部/卷跳转；
- 内嵌图片随文缩放，不会像 PDF 那样被固定版心裁切。
PDF 只适合「版式必须固定」的场景，长文连续阅读不如 EPUB。

用法：
    cd scripts
    python3 series_epub.py --book cpp
    python3 series_epub.py --book python
    python3 series_epub.py --all
"""
import argparse
import html
import re
import uuid
import zipfile
from pathlib import Path

PROJECT_ROOT = Path(__file__).parent.parent
KB_ROOT = PROJECT_ROOT.parent / "历史学习资料" / "历史学习"
BOOKS = {"cpp": "孤苑白首二十年", "python": "副教主倒灶"}

CSS = """
html, body { margin: 0; padding: 0; }
body { line-height: 1.75; text-indent: 0; word-wrap: break-word; }
h1 { font-size: 1.6em; line-height: 1.4; margin: 1.2em 0 0.6em; text-align: center; }
h2 { font-size: 1.25em; line-height: 1.4; margin: 1.4em 0 0.5em; page-break-before: always; }
h3 { font-size: 1.1em; margin: 1.2em 0 0.4em; }
p { margin: 0 0 0.75em; text-indent: 2em; text-align: justify; }
p.meta { text-indent: 0; color: #666; font-size: 0.9em; margin-bottom: 1.2em; }
blockquote { margin: 0.8em 2em; padding-left: 0.8em; border-left: 2px solid #bbb; color: #444; }
blockquote p { text-indent: 0; }
img { max-width: 100%; height: auto; display: block; margin: 1em auto; }
hr { border: 0; border-top: 1px solid #ccc; margin: 1.4em 0; }
ul, ol { margin: 0.6em 0 0.8em 1.5em; }
li { margin: 0.2em 0; }
a { color: inherit; text-decoration: none; }
"""

IMG_RE = re.compile(r'^!\[([^\]]*)\]\(([^)]+)\)\s*$')
HEAD_RE = re.compile(r'^(#{1,6})\s+(.*)$')
ANCHOR_RE = re.compile(r'\[([^\]]+)\]\(#([^)]+)\)')


def anchor(text: str) -> str:
    s = re.sub(r'[^\w\u4e00-\u9fff \-]', '', text)
    return re.sub(r'\s+', '-', s.strip())


def esc(s: str) -> str:
    return html.escape(s, quote=False)


def inline(s: str) -> str:
    s = esc(s)
    s = re.sub(r'`([^`]+)`', r'<code>\1</code>', s)
    s = re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', s)
    s = re.sub(r'(?<!\*)\*([^*\n]+)\*(?!\*)', r'<em>\1</em>', s)
    # 同文档锚点链接
    s = ANCHOR_RE.sub(lambda m: '<a href="#%s">%s</a>' % (m.group(2), m.group(1)), s)
    return s


def md_to_xhtml(md: str, img_map: dict, img_prefix: str) -> str:
    """把卷内 Markdown 转 XHTML 片段。img_map: 原文件名→EPUB内新文件名。"""
    out, para = [], []

    def flush():
        if para:
            out.append("<p>%s</p>" % inline("".join(para)))
            para.clear()

    for raw in md.splitlines():
        line = raw.rstrip()
        s = line.strip()
        if not s:
            flush()
            continue
        m = HEAD_RE.match(s)
        if m:
            flush()
            level = len(m.group(1))
            text = m.group(2).strip()
            if level == 1:
                out.append('<h1 id="%s">%s</h1>' % (anchor(text), inline(text)))
            elif level == 2:
                out.append('<h2 id="%s">%s</h2>' % (anchor(text), inline(text)))
            else:
                out.append('<h3 id="%s">%s</h3>' % (anchor(text), inline(text)))
            continue
        if re.fullmatch(r'-{3,}', s):
            flush()
            out.append("<hr/>")
            continue
        m = IMG_RE.match(s)
        if m:
            flush()
            src = m.group(2).split("/")[-1]
            new = img_map.get(src)
            if new:
                out.append('<p><img src="%s%s" alt="%s"/></p>' % (img_prefix, new, esc(m.group(1))))
            continue
        if s.startswith(">"):
            flush()
            txt = s.lstrip(">").strip()
            if txt.startswith("写作日期"):
                out.append('<p class="meta">%s</p>' % inline(txt))
            else:
                out.append("<blockquote><p>%s</p></blockquote>" % inline(txt))
            continue
        if re.match(r'^[-*]\s+', s):
            flush()
            out.append("<p>%s</p>" % inline(re.sub(r'^[-*]\s+', "· ", s)))
            continue
        para.append(s)
    flush()
    return "\n".join(out)


def split_volumes(md: str) -> tuple[str, str]:
    """返回 (卷标题, 正文)。"""
    m = re.search(r'^#\s+(.+)$', md, re.M)
    title = m.group(1).strip() if m else ""
    return title, md


def build_epub(book_key: str, out_path: Path) -> dict:
    book = BOOKS[book_key]
    root = KB_ROOT / "outputs" / "books" / book
    index_md = (root / "00_总目录.md").read_text(encoding="utf-8")
    book_title = re.search(r'^#\s+(.+)$', index_md, re.M).group(1).strip()

    # 收集卷：先找 部目录，再找卷文件
    volumes = []   # [(part_title, vol_title, path)]
    parts = sorted([d for d in root.iterdir()
                    if d.is_dir() and not d.name.startswith(("_", "."))])
    if parts:
        for d in parts:
            for v in sorted(d.glob("*.md")):
                if v.name.startswith("00_"):
                    continue
                volumes.append((d.name, v))
    else:
        for v in sorted(root.glob("*.md")):
            if v.name.startswith("00_"):
                continue
            volumes.append(("", v))

    uid = "urn:uuid:%s" % uuid.uuid5(uuid.NAMESPACE_URL, "book:" + book_title)
    files = []      # (id, href, title, part)
    images = {}     # new_name -> bytes

    for i, (part, vp) in enumerate(volumes, 1):
        md = vp.read_text(encoding="utf-8")
        title, _ = split_volumes(md)
        # 图片
        img_map = {}
        for m in re.finditer(r'!\[[^\]]*\]\(_assets/([^)]+)\)', md):
            name = m.group(1)
            src = vp.parent / "_assets" / name
            if not src.exists():
                continue
            new = "img_%02d_%s" % (i, name)
            img_map[name] = new
            images[new] = src.read_bytes()
        body = md_to_xhtml(md, img_map, "../images/")
        xhtml = """<?xml version="1.0" encoding="utf-8"?>
<!DOCTYPE html>
<html xmlns="http://www.w3.org/1999/xhtml" xml:lang="zh-CN">
<head><meta charset="utf-8"/><title>%s</title><link rel="stylesheet" href="../style.css"/></head>
<body>
%s
</body></html>
""" % (esc(title), body)
        href = "text/v%02d.xhtml" % i
        files.append((href, xhtml, title, part))

    # nav.xhtml（部 → 卷）
    nav_items = []
    by_part = {}
    for href, _, title, part in files:
        by_part.setdefault(part, []).append((href, title))
    for part, items in by_part.items():
        if part:
            nav_items.append("<li><span>%s</span><ol>" % esc(part))
            for href, title in items:
                nav_items.append('<li><a href="%s">%s</a></li>' % (href, esc(title)))
            nav_items.append("</ol></li>")
        else:
            for href, title in items:
                nav_items.append('<li><a href="%s">%s</a></li>' % (href, esc(title)))
    nav = """<?xml version="1.0" encoding="utf-8"?>
<!DOCTYPE html>
<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" xml:lang="zh-CN">
<head><meta charset="utf-8"/><title>目录</title><link rel="stylesheet" href="style.css"/></head>
<body><nav epub:type="toc" id="toc"><h1>目录</h1><ol>
%s
</ol></nav></body></html>
""" % "\n".join(nav_items)

    manifest, spine = [], []
    for i, (href, _, title, _) in enumerate(files, 1):
        manifest.append('<item id="v%d" href="%s" media-type="application/xhtml+xml"/>' % (i, href))
        spine.append('<itemref idref="v%d"/>' % i)
    for name in sorted(images):
        manifest.append('<item id="%s" href="images/%s" media-type="image/png"/>' %
                        (re.sub(r'[^A-Za-z0-9_]', '_', name), name))
    opf = """<?xml version="1.0" encoding="utf-8"?>
<package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="bookid" xml:lang="zh-CN">
<metadata xmlns:dc="http://purl.org/dc/elements/1.1/">
<dc:identifier id="bookid">%s</dc:identifier>
<dc:title>%s</dc:title>
<dc:language>zh-CN</dc:language>
<dc:creator>周老师</dc:creator>
<meta property="dcterms:modified">2026-12-03T00:00:00Z</meta>
</metadata>
<manifest>
<item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/>
<item id="css" href="style.css" media-type="text/css"/>
%s
</manifest>
<spine>
%s
</spine>
</package>
""" % (uid, esc(book_title), "\n".join(manifest), "\n".join(spine))

    container = """<?xml version="1.0" encoding="utf-8"?>
<container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container">
<rootfiles><rootfile full-path="OEBPS/content.opf" media-type="application/oebps-package+xml"/></rootfiles>
</container>
"""

    out_path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(out_path, "w") as z:
        z.writestr("mimetype", "application/epub+zip", compress_type=zipfile.ZIP_STORED)
        z.writestr("META-INF/container.xml", container, compress_type=zipfile.ZIP_DEFLATED)
        z.writestr("OEBPS/content.opf", opf, compress_type=zipfile.ZIP_DEFLATED)
        z.writestr("OEBPS/nav.xhtml", nav, compress_type=zipfile.ZIP_DEFLATED)
        z.writestr("OEBPS/style.css", CSS, compress_type=zipfile.ZIP_DEFLATED)
        for href, xhtml, _, _ in files:
            z.writestr("OEBPS/" + href, xhtml, compress_type=zipfile.ZIP_DEFLATED)
        for name, data in images.items():
            z.writestr("OEBPS/images/" + name, data, compress_type=zipfile.ZIP_DEFLATED)

    return {"book": book_title, "volumes": len(files), "images": len(images),
            "epub": str(out_path), "size_mb": round(out_path.stat().st_size / 1024 / 1024, 2)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--book", choices=list(BOOKS), default=None)
    ap.add_argument("--all", action="store_true")
    args = ap.parse_args()
    keys = list(BOOKS) if args.all or not args.book else [args.book]
    out_dir = KB_ROOT / "outputs" / "books-epub"
    for k in keys:
        r = build_epub(k, out_dir / ("%s.epub" % BOOKS[k]))
        print(r)


if __name__ == "__main__":
    main()
