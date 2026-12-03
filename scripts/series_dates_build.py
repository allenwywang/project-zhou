#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""增量刷新日期主表 series_dates.py。

策略
- **已有条目一律不覆盖**：定年结论一旦写入就稳定，避免每次重算漂移。
- 新增编号（新同步进来的 PDF）：坚果云登记日 + PDF 导出日 → A 级；
  只有导出日 → B 级；两者都无 → 按编号序顺延（C 级）。
- 同时补登记源 PDF 页数到 data/series_pdf_meta.json，供带图排版使用。

用法：cd scripts && python3 series_dates_build.py
"""
import json
import re
from pathlib import Path

import fitz

import series_dates

PROJECT_ROOT = Path(__file__).parent.parent
ARCHIVE = PROJECT_ROOT / "周老师茶馆历史文档"
HTML = PROJECT_ROOT / "data" / "jianguoyun_page.html"
META = PROJECT_ROOT / "data" / "series_pdf_meta.json"
OUT = Path(__file__).parent / "series_dates.py"

DIR_OF = {"cpp": "C++学习材料", "python": "Python学习材料", "wp": "Python学习材料"}


def parse_nuts() -> tuple[dict, dict]:
    """从坚果云快照解析 python/外篇 的 MMDD。"""
    if not HTML.exists():
        return {}, {}
    c = HTML.read_text(encoding="utf-8")
    lines = re.sub(r'</?(code|pre|div|p)>', '', c).splitlines()
    pat = re.compile(r'^(\d{4})更新[：:]\s*(.+?)\s*[：:]\s*(\/?i[a-zA-Z0-9/]{8,})')
    py, wp = {}, {}
    for l in lines:
        s = re.sub(r'</span>', '', re.sub(r'<span class="hljs-[^"]*">', '', l)).strip()
        m = pat.match(s)
        if not m:
            continue
        name = re.sub(r'[：:]', '', m.group(2))
        mm = re.match(r'^(?:python学习材料|pytho学习材料|ptyhon学习材料|python|Python)(\d+)$', name)
        if mm:
            py.setdefault(int(mm.group(1)), m.group(1))
            continue
        mm = re.match(r'^(?:外篇|WP|wp)(\d+)$', name)
        if mm:
            wp.setdefault(int(mm.group(1)), m.group(1))
    return py, wp


def scan_archive() -> tuple[dict, dict]:
    """返回 ({series: {num: (file, creationDate)}}, {rel: pages})。"""
    found = {"cpp": {}, "python": {}, "wp": {}}
    pages = {}
    for series, d in DIR_OF.items():
        for p in sorted((ARCHIVE / d).glob("*.pdf")):
            n = p.name
            num = None
            if series == "cpp":
                m = re.match(r'^孤苑白首二十年[（(](\d+)[）)]', n)
                if m:
                    num = int(m.group(1))
            elif series == "python":
                m = re.match(r'^[Pp]ython学习材料(\d+)\.pdf$', n)
                if m:
                    num = int(m.group(1))
            else:
                m = re.match(r'^外篇\s*(\d+)\s*\.pdf$', n)
                if m:
                    num = int(m.group(1))
            if num is None:
                continue
            try:
                doc = fitz.open(str(p))
                cd = doc.metadata.get("creationDate") or ""
                pages["%s/%s" % (d, n)] = len(doc)
                first = doc[0].get_text() if len(doc) else ""
                doc.close()
            except Exception:
                cd = ""
                first = ""
            # 文件名与正文编号不一致（如（215）.pdf 实装 216 篇）→ 不登记
            im = re.search(r'(?:孤苑白首二十年|副教主倒灶|外篇)\s*[（(]?\s*(\d+)', first)
            if im and int(im.group(1)) != num:
                continue
            # 小写 python学习材料 优先于大写重复件
            if series == "python" and num in found[series] and not n.startswith("python学习材料"):
                continue
            found[series][num] = (n, cd)
    return found, pages


def cd_date(s: str):
    m = re.match(r"D:(\d{4})(\d{2})(\d{2})", s or "")
    return (int(m.group(1)), int(m.group(2)), int(m.group(3))) if m else None


def fmt(d) -> str:
    return "%04d-%02d-%02d" % d


def merge(tables: dict, found: dict, nuts_py: dict, nuts_wp: dict) -> tuple[dict, list]:
    added = []
    for series in ("cpp", "python", "wp"):
        table = tables[series]
        nums = sorted(found[series])
        nuts = nuts_py if series == "python" else (nuts_wp if series == "wp" else {})
        for num in nums:
            if str(num) in table:
                continue
            fname, cd_raw = found[series][num]
            cd = cd_date(cd_raw)
            mmdd = nuts.get(num)
            if mmdd and cd and (int(mmdd[:2]), int(mmdd[2:])) == (cd[1], cd[2]):
                date, src = fmt(cd), "cd-exact"
            elif mmdd and cd and abs(int(mmdd[:2]) * 100 + int(mmdd[2:]) - (cd[1] * 100 + cd[2])) <= 11:
                date, src = "%04d-%s-%s" % (cd[0], mmdd[:2], mmdd[2:]), "cd-near"
            elif cd:
                date, src = fmt(cd), "cd-export"
            elif mmdd:
                prev = table.get(str(num - 1))
                year = int(prev["date"][:4]) if prev else 2026
                date, src = "%04d-%s-%s" % (year, mmdd[:2], mmdd[2:]), "seq"
            else:
                prev = table.get(str(num - 1))
                import datetime
                base = datetime.date.fromisoformat(prev["date"]) if prev else datetime.date(2026, 12, 3)
                date, src = (base + datetime.timedelta(days=1)).isoformat(), "seq"
            table[str(num)] = {"date": date, "file": fname, "src": src,
                               "cd": "%04d-%02d-%02d" % cd if cd else None}
            added.append((series, num, date, src))
        # 已有条目的 file 若为空则补
        for num in nums:
            k = str(num)
            if k in table and not table[k].get("file"):
                table[k]["file"] = found[series][num][0]
    return tables, added


def write_module(tables: dict):
    def pyrepr(x):
        s = json.dumps(x, ensure_ascii=False, indent=4, sort_keys=True)
        return s.replace(': null', ': None').replace(': true', ': True').replace(': false', ': False')

    src = '''#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""C++ / Python 两系列的写作日期主表（唯一事实源）。

由 scripts/series_dates_build.py 增量维护：已有条目只增不改，新编号按
「坚果云登记日 + PDF 导出日」定级。定年口径见知识库
outputs/series-book/日期核对表.md。
"""
_RULE = "2026-12-03.1"

CPP = %s

PYTHON = %s

WP = %s


def build_tables() -> dict:
    return {"cpp": CPP, "python": PYTHON, "wp": WP, "rule_version": _RULE}
''' % (pyrepr(tables["cpp"]), pyrepr(tables["python"]), pyrepr(tables["wp"]))
    OUT.write_text(src, encoding="utf-8")


def main():
    tables = series_dates.build_tables()
    nuts_py, nuts_wp = parse_nuts()
    found, pages = scan_archive()
    tables, added = merge(tables, found, nuts_py, nuts_wp)
    write_module(tables)

    old = json.loads(META.read_text(encoding="utf-8")) if META.exists() else {}
    # 只补新条目，不覆盖已有的原始页数（反刷后的 PDF 页数会变，不能当排版依据）
    for k, v in pages.items():
        old.setdefault(k, v)
    META.write_text(json.dumps(old, ensure_ascii=False, indent=1), encoding="utf-8")

    print("日期表: C++ %d / Python %d / 外篇 %d"
          % (len(tables["cpp"]), len(tables["python"]), len(tables["wp"])))
    print("新增 %d 条" % len(added))
    for a in added[:30]:
        print("  ", a)


if __name__ == "__main__":
    main()
