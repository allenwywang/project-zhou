#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成两系列整理项目的交付文档：日期核对表、文件迁移清单、迁移说明。

产出位置：KB/outputs/series-book/
    日期核对表.md
    日期核对表_C++孤苑白首二十年.csv
    日期核对表_Python副教主倒灶_正文.csv
    日期核对表_Python副教主倒灶_外篇.csv
    文件迁移清单.csv
    文件迁移清单.md

用法：cd scripts && python3 series_report.py
"""
import csv
import json
from collections import Counter
from pathlib import Path

import series_dates

PROJECT_ROOT = Path(__file__).parent.parent
KB_ROOT = PROJECT_ROOT.parent / "历史学习资料" / "历史学习"
SERIES_DIR = KB_ROOT / "raw" / "articles" / "茶馆杂谈" / "系列"
BOOKS_DIR = KB_ROOT / "outputs" / "books"
OUT = KB_ROOT / "outputs" / "series-book"

CJK = lambda s: s


def evidence_class(src: str) -> str:
    if "cd-exact" in src:
        return "A 双证：坚果云月日 + 导出日精确吻合"
    if "cd-near" in src:
        return "A 双证：坚果云月日与导出日相差≤1天（取坚果云）"
    if "cd-export" in src:
        return "B 单证：PDF 导出日（作者 Word 定稿导出）"
    if "inferred-anchor" in src:
        return "C 推断：公众号连载进度锚点插值"
    if "interp-anchor" in src:
        return "C 推断：作者后记 + 公众号双锚点插值"
    if "seq" in src:
        return "C 推断：编号序"
    return src


def write_csv(path: Path, header: list, rows: list):
    with open(path, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


def build():
    OUT.mkdir(parents=True, exist_ok=True)
    t = series_dates.build_tables()

    # ---------- 日期核对表 CSV ----------
    cpp_rows = []
    for k in sorted(t["cpp"], key=lambda x: (int(x) if x.isdigit() else 9999, x)):
        v = t["cpp"][k]
        cpp_rows.append([k, v["date"], v.get("cd") or "", v.get("file") or "",
                         evidence_class(v["src"]), v["src"]])
    write_csv(OUT / "日期核对表_C++孤苑白首二十年.csv",
              ["编号", "确认写作日期", "PDF导出日", "源文件", "证据等级", "原始依据"], cpp_rows)

    py_rows = []
    for k in sorted(t["python"], key=int):
        v = t["python"][k]
        py_rows.append(["python" + k, v["date"], v.get("cd") or "", v.get("file") or "",
                        evidence_class(v["src"]), v["src"]])
    write_csv(OUT / "日期核对表_Python副教主倒灶_正文.csv",
              ["编号", "确认写作日期", "PDF导出日", "源文件", "证据等级", "原始依据"], py_rows)

    wp_rows = []
    for k in sorted(t["wp"], key=int):
        v = t["wp"][k]
        wp_rows.append(["外篇" + k, v["date"], v.get("cd") or "", v.get("file") or "",
                        evidence_class(v["src"]), v["src"]])
    write_csv(OUT / "日期核对表_Python副教主倒灶_外篇.csv",
              ["编号", "确认写作日期", "PDF导出日", "源文件", "证据等级", "原始依据"], wp_rows)

    # ---------- 文件迁移清单 ----------
    series_meta = [("cpp", "孤苑白首二十年", t["cpp"]),
                   ("python", "副教主倒灶", t["python"]),
                   ("wp", "副教主倒灶", t["wp"])]
    mig_rows = []
    for key, book, table in series_meta:
        for k in sorted(table, key=lambda x: (int(x) if x.isdigit() else 9999, x)):
            v = table[k]
            num = int(k) if k.isdigit() else None
            if key == "cpp":
                title = "孤苑白首二十年（%d）" % num if num else k
            elif key == "wp":
                title = "外篇%s" % k
            else:
                title = "副教主倒灶（%s）" % k
            md_rel = "raw/articles/茶馆杂谈/系列/%s/%s/%s_%s.md" % (
                book, v["date"][:4], v["date"], title)
            if not (KB_ROOT / md_rel).exists():
                md_rel = "（缺失：源 PDF 不存在）"
            mig_rows.append([book, k, title, v["date"], v.get("file") or "",
                             md_rel, evidence_class(v["src"])])
    write_csv(OUT / "文件迁移清单.csv",
              ["系列", "编号", "标题", "写作日期", "源PDF", "输出Markdown", "证据等级"], mig_rows)

    # ---------- 统计 ----------
    def dist(table):
        return Counter(evidence_class(v["src"]) for v in table.values())

    cpp_year = Counter(v["date"][:4] for v in t["cpp"].values())
    py_year = Counter(v["date"][:4] for v in t["python"].values())
    wp_year = Counter(v["date"][:4] for v in t["wp"].values())

    n_cpp_md = sum(1 for _ in (SERIES_DIR / "孤苑白首二十年").rglob("*.md"))
    n_py_md = sum(1 for _ in (SERIES_DIR / "副教主倒灶").rglob("*.md"))
    book_files = []
    for b in ("孤苑白首二十年", "副教主倒灶"):
        for p in sorted((BOOKS_DIR / b).rglob("*.md")):
            book_files.append((p, p.stat().st_size))

    # ---------- 日期核对表.md ----------
    def ev_table(d):
        lines = ["| 证据等级 | 篇数 |", "|---|---|"]
        for k, v in sorted(d.items()):
            lines.append("| %s | %d |" % (k, v))
        return "\n".join(lines)

    md = """# 两系列日期核对表（C++ / Python）

> 生成方式：`scripts/series_report.py`　·　日期主表：`scripts/series_dates.py`
> 逐篇明细见同目录三份 CSV。

## 一、结论速览

| 系列 | 篇数（实存） | 写作时段 | 主要证据 |
|---|---|---|---|
| C++《孤苑白首二十年》 | 228（正文 218 + 外篇 9 + 后记 1；缺 18/19/215） | 2018-11-09 ~ 2019-09-21 | 导出日（192）+ 双锚插值（38） |
| Python《副教主倒灶》正文 | 938 号（实存 937，第 26 篇源头缺失） | 2018-11-22 ~ 2026-11-30 | 坚果云+导出日（638）+ 导出日（268）+ 插值（32） |
| Python《副教主倒灶》外篇 | 354 | 2019-12-09 ~ 2026-11-30 | 坚果云+导出日（276）+ 导出日（77）+ 推断（1） |

**全部编号序零日期倒挂**（Python 正文 938 条、外篇 354 条、C++ 218 条均严格单调）。

## 二、定年方法（按证据强度）

1. **坚果云列表日期（A 级）**
   坚果云分享页登记的「MMDD 更新」是首要参考。快照 `data/jianguoyun_page.html`
   含 1841 条条目，其中 python 638 条、WP/外篇 277 条。
   实测 **634/638 条 Python 正文的坚果云月日与 PDF 导出日月日完全一致**，
   说明该列表就是逐篇更新日；个别相差 1 天的按坚果云登记日为准。

2. **PDF 导出日（B 级）**
   两系列 PDF 均为作者用 Word 定稿导出，`creationDate` 即写作当日或次日。
   用于坚果云未覆盖的编号段（Python 1–298 部分、外篇 1–76、C++ 39–221）。
   C++ 段导出日几乎逐日递增，与作者《之后记》自述「从 2018-11-07 到 2019-09-21，
   221 章正文，9 篇外篇，9 个多月」完全吻合，构成独立验证。

3. **锚点插值（C 级，仅补缺口）**
   只用于两条证据都缺失的段落，锚点均取作者原文自述：
   - C++ 第 1–38 篇：后记起笔日 2018-11-07 + 公众号《我又低调粗线了……》
     （2019-01-05）「孤苑白首二十年系列已经更新到第 22 篇」 +
     《黑屋杂谈（1）》（2019-03-14）「已更新到第 57 篇」；
   - Python 第 1–32 篇：公众号（2019-01-05）「副教主倒灶已经更新到第 30 篇」。

## 三、证据分布

### C++《孤苑白首二十年》
%s

### Python 正文
%s

### Python 外篇
%s

## 四、按年分布

| 年份 | C++ | Python 正文 | Python 外篇 |
|---|---|---|---|
%s

## 五、逐条核出的异常（已在主表中处理）

1. **`python93:7` 是编号 937，不是 93**（名称内夹半角冒号，按 AGENTS.md §4.1 去冒号拼接）。
2. **坚果云条目 `0145更新：Python488` 是 `0415` 的笔误**（上下文 0413→0414→0416→0417 连续，PDF 导出日亦为 04-15），已按 04-15 采信。
3. **C++ 文件名 `孤苑白首二十年（215）.pdf` 里装的是第 216 篇正文**（PDF 内标题为「（216）」）；
   真正的第 215 篇在资料库中缺失。主表按内文编号归属，不按文件名。
4. **C++ 第 18、19 篇缺失**（作者当年被 404，合订卷 `（2-38）` 从 17 直接跳到 20）。
5. **Python 第 26 篇缺失**（合订卷 `22-32` 从 25 直接跳到 27）。
6. **`外篇275 .pdf` 文件名含多余空格**，已按 275 号处理。
7. **Python 196–198 的导出日互相倒挂**（作者补写旧篇），按编号序归一到 08-19/08-20/08-21。

## 六、已知限制

- C 级（推断）共 70 篇：C++ 1–38（38 篇）+ Python 1–32（32 篇）。
  这些段落没有任何一篇 PDF 的独立日期证据，日期为**按锚点线性插值**，
  误差估计在 ±3 天以内，仅供阅读排序使用，不作史实引用依据。
- 坚果云快照是滚动列表，Python 1–92、94–298 等早期编号本来就不在其中，
  无法从该快照恢复，只能依赖导出日。
- C++ 缺失 18/19/215 三篇；Python 缺失第 26 篇。缺失不等于遗漏归档——
  原 PDF 在资料库中同样不存在，属于源头缺失。

## 七、字段说明（CSV）

| 字段 | 含义 |
|---|---|
| 编号 | 系列内篇号；C++ 外篇为「外篇N」，后记为「之后记」 |
| 确认写作日期 | 本表采用的最终日期（YYYY-MM-DD） |
| PDF导出日 | PDF `creationDate`，仅作证据，不一定等于写作日 |
| 源文件 | 资料库中的 PDF 文件名 |
| 证据等级 | A/B/C 三级，见第二节 |
| 原始依据 | 机器可读的定年来源标记 |
""" % (ev_table(dist(t["cpp"])), ev_table(dist(t["python"])), ev_table(dist(t["wp"])),
       "\n".join("| %s | %d | %d | %d |" % (y, cpp_year.get(y, 0), py_year.get(y, 0), wp_year.get(y, 0))
                 for y in sorted(set(cpp_year) | set(py_year) | set(wp_year))))
    (OUT / "日期核对表.md").write_text(md, encoding="utf-8")

    # ---------- 文件迁移清单.md ----------
    total_src = len(set(r[4] for r in mig_rows if r[4]))
    n_missing = sum(1 for r in mig_rows if r[5].startswith("（缺失"))
    vol_lines = []
    for b in ("孤苑白首二十年", "副教主倒灶"):
        vols = sorted((BOOKS_DIR / b).rglob("*.md"))
        vol_lines.append("### %s" % b)
        vol_lines.append("")
        for p in vols:
            rel = p.relative_to(BOOKS_DIR)
            vol_lines.append("- `%s`　%.0f KB" % (rel, p.stat().st_size / 1024))
        vol_lines.append("")

    mm = """# 文件迁移清单（摘要）

> 逐篇明细见 `文件迁移清单.csv`（%d 行）。

## 一、总账

| 项目 | 数量 |
|---|---|
| 源 PDF（去重后） | %d |
| 转换后 Markdown | %d |
| 编号存在但源 PDF 缺失 | %d |
| 抽取配图 PNG | %d |
| 书稿文件（含目录） | %d |

源 PDF 全部**保留原位**（`周老师茶馆历史文档/C++学习材料/`、`Python学习材料/`），
本操作是**复制性迁移**，不移动、不删除原始资料。

## 二、Markdown 落点

```
历史学习知识库/
└── raw/articles/茶馆杂谈/系列/
    ├── 孤苑白首二十年/<年>/<日期>_<标题>.md   ← %d 篇（实存）
    └── 副教主倒灶/<年>/<日期>_<标题>.md       ← %d 篇（实存，含外篇）
        ├── <日期>_副教主倒灶（N）.md
        └── <日期>_外篇N.md
```
配图在各年份目录下的 `_assets/`。

## 三、书稿落点

```
历史学习知识库/outputs/books/
├── 孤苑白首二十年/
│   ├── 00_总目录.md
│   ├── 01_2018-11至2019-05.md
│   └── 02_2019-05至2019-09.md
└── 副教主倒灶/
    ├── 00_总目录.md
    ├── 第1部/{00_部目录, 01～03 卷}.md
    ├── 第2部/{00_部目录, 01～03 卷}.md
    └── 第3部/{00_部目录, 01～03 卷}.md
```

%s
## 四、PDF 反刷记录（2026-12-03）

- 资料库两系列 PDF 已按清洗后的纯文字正文**原位重写**：1476 个（C++ 194 + Python 1282 引用项），
  另同步重建重复件 `（216）.pdf` 1 个；`（197）去图.pdf` 为原件副本，未动。
- 新 PDF 为 A4、纯文字、无广告/链接/装饰图；正文首行缩进、小节标记独立成行、页脚页码 `N / M`。
- 原始 PDF 完整备份于 `data/series_pdf_backup_<时间戳>/`（约 335 MB），可随时回滚。
- 体积从 335 MB 降到约 20 MB；1478 个 PDF 全部通过「首尾指纹 + 字数比」校验，0 篇残留链接。
- 配图仍在 `raw/articles/茶馆杂谈/系列/<系列>/<年>/_assets/`，书稿 EPUB 内嵌，PDF 不再含图。

## 五、后续增量更新（Python 仍在连载）

每次同步把新 PDF 归档进资料库后，执行一次：

```bash
cd scripts && python3 series_update.py
```

它会依次完成：刷新日期主表（新编号按坚果云登记日 + PDF 导出日补登，**既有条目不覆盖**）
→ 只转换新增/内容变化的 PDF 为 Markdown → 只反刷对应的 PDF（带配图）
→ 重建书稿与 EPUB → 刷新本清单。

- `--full`：全量重跑；
- `--no-pdf`：只更新 Markdown 与书稿，不动资料库 PDF。

增量状态记录在 `data/series_manifest.json`（PDF 内容哈希）与各篇 Markdown 的
`layout_rule` 字段：Markdown 已存在且规则一致、PDF 内容未变时自动跳过。

## 六、命名与溯源

- 单篇 MD 命名：`写作日期_标题.md`，frontmatter 记录 `number / date / date_basis / source_pdf`。
- 书稿每篇题下再标 `> 写作日期：YYYY-MM-DD`，与单篇一致。
- 书稿按写作日期排序，同日按篇号；外篇按写作日穿插在正文之间，后记固定收尾。
""" % (len(mig_rows), total_src, len(mig_rows) - n_missing, n_missing,
       len(list((BOOKS_DIR).rglob("*.png"))),
       len(list((BOOKS_DIR).rglob("*.md"))),
       n_cpp_md, n_py_md,
       "\n".join(vol_lines))
    (OUT / "文件迁移清单.md").write_text(mm, encoding="utf-8")

    print("生成完成：")
    for p in sorted(OUT.iterdir()):
        print("  ", p.name, p.stat().st_size, "bytes")


if __name__ == "__main__":
    build()
