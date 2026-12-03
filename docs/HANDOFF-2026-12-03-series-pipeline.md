# Handoff — C++/Python 系列整理 + 同步技能集成

> 交接时间：2026-12-03　·　接手人请先读本文件，再读 `AGENTS.md`（项目唯一事实源）。
> 用户当前模型 429，故由另一 agent 接力。全部内容已实测，未验证的地方明确标注。

## 1. 一句话目标

把资料库 `周老师茶馆历史文档/{C++学习材料,Python学习材料}/` 的两条连载（**《孤苑白首二十年》** = C++ 目录，**《副教主倒灶》** = Python 目录）按真实写作日期整理成 Markdown、带配图的资料库 PDF、书稿与 EPUB，并把这套管线嵌入每次文档同步，自动增量更新。

## 2. 已完成（含验收）

### 2.1 日期核对

- 主表：`scripts/series_dates.py`（`CPP` / `PYTHON` / `WP` 三张表）。
  230 / 938 / 354 条，编号序**零倒挂**。
- 定年证据：坚果云登记日（`data/jianguoyun_page.html`，634/638 条与 PDF 导出日月日精确吻合）+ PDF `creationDate` + 公众号连载进度锚点（C 级 70 篇）。
- 交付：知识库 `outputs/series-book/日期核对表.md` + 三份 CSV（逐篇）。
- 关键异常已核出：`python93:7` = 937；坚果云 `0145` = `0415` 笔误；`孤苑白首二十年（215）.pdf` 实装第 216 篇；源头缺失 C++ 18/19/215、Python 26。

### 2.2 Markdown / PDF / 书稿

| 产物 | 位置 | 实测 |
|---|---|---|
| 单篇 MD | `历史学习资料/历史学习/raw/articles/茶馆杂谈/系列/` | 1519 篇（C++ 228 / Python 1291 = 正文 937 + 外篇 354） |
| 资料库 PDF | `project-zhou/周老师茶馆历史文档/{C++学习材料,Python学习材料}/` | 1478 个 / 3284 页 / **110 张内嵌图** / 0 广告链接 |
| 书稿 MD | `历史学习资料/历史学习/outputs/books/` | 16 文件（C++ 1 册 2 卷；Python 3 部 9 卷） |
| EPUB | `历史学习资料/历史学习/outputs/books-epub/` | 2 本，均含图，带部/卷目录 |
| 交付文档 | `历史学习资料/历史学习/outputs/series-book/` | 日期核对表 + 迁移清单（含 PDF 反刷记录、增量更新说明） |
| 原始备份 | `project-zhou/data/series_pdf_backup_20261203_135341/` | 335 MB / 1478 PDF，可整目录回滚 |

- PDF 为 A4 纯文字 + 配图，按原 PDF 页比例插图，题注「原文配图（第 N 页）」。
  用 `china-s` 内建字体手工排版（MuPDF HTML 引擎会产生 `ﬀ` 连字，禁用不了）。
- 终检：MD 0 污染、书稿内链/图片 0 失效、PDF 0 异常。

### 2.3 脚本（全在 `project-zhou/scripts/`）

```
series_dates.py         日期主表（唯一事实源）
series_dates_build.py   新编号自动定级，既有条目不覆盖；补记 PDF 原始页数
series_to_md.py         PDF → Markdown（合订卷拆篇、抽图、广告清理）
series_manifest.py      PDF 内容哈希清单
series_repdf.py         用 Markdown 反刷资料库 PDF（带配图）
series_update.py        一键增量链（见下）
series_books.py / series_epub.py / series_report.py
```

一键链：`cd scripts && env -u PYTHONPATH /usr/bin/python3 series_update.py`
顺序：日期刷新 → 增量转 MD → 增量反刷 PDF → 重建书稿/EPUB → 刷新清单。
**幂等已验证**：连续两次执行，日期新增 0、1830 个源单元跳过、1476 个 PDF 跳过。

### 2.4 同步技能集成（已完成部分）

- `project-zhou/.kimi-code/skills/chaguan-sync/SKILL.md`
  - 铁律新增第 6 条：同步后必须跑 `series_update.py`；
  - 新增「阶段 2.5：系列管线（C++/Python，每次同步必跑）」；
  - 收尾报告要求汇报系列管线结果。
- `project-zhou/.claude/skills/doc-ingest/scripts/run_lanzou_sync.sh`
  - 原 `exec sync.py` 改为顺序执行：先 `sync.py`，再 `series_update.py`；
  - 退出码约定：0 全成功；4 = 同步成功但系列管线失败；同步本身失败则原码透传。
  - 已过 `bash -n` 语法检查。
- `project-zhou/AGENTS.md` 第 26 行 scripts 清单已补全部 `series_*.py`（文件 28948 字节，已接近体量预算，谨慎增删）。

## 3. 剩余待办（按优先级）

### P0 — 新文章的原始 PDF 备份缺口（**建议优先处理**）

`series_update.py` 调 `series_repdf.py --apply --no-backup`，即每次同步都**原地覆盖**资料库 PDF。
当前存量原件已在 `data/series_pdf_backup_20261203_135341/` 留底，但**未来新同步进来的 PDF 原件没有留底**。

建议改法（改 `scripts/series_repdf.py`）：
1. 新增 `data/series_pdf_originals.json`，记录每个 PDF 相对路径 → 原始文件 sha1；
2. 覆盖前，若该 rel 未登记，先把当前文件复制到 `data/series_pdf_originals/<rel>` 并记哈希；
3. 已登记的直接覆盖，不重复备份。
这样每个原始件只留一份，避免每同步一次就复制 40 MB。

### P1 — 文档一致性（两处，补一句话即可）

1. `.claude/skills/doc-ingest/SKILL.md`：在「## 管线 A：坚果云+蓝奏云」的 9 步流水线说明后加一段——
   `run_lanzou_sync.sh` 现已在同步后自动执行 `series_update.py`，完成 C++/Python 两系列的日期、MD、带图 PDF、书稿与 EPUB 增量更新。
   当前该文件 `grep series_update` = 0。
2. `AGENTS.md`：`## 5.5 定期同步的标准执行流程（项目级 Skill）`（注意是 `##` 不是 `###`）下补一行——
   `sync.py`/skill 流程结束后由 `series_update.py` 做系列增量；不要用 `--full` 例行重跑。

### P2 — 收尾

1. 写一条知识库日志到 `历史学习资料/历史学习/log/20261203.md`，记录「skill 集成 + P0 备份缺口」。
2. `project-zhou/outputs/` 目前 `git status` 为未跟踪（`?? outputs/`）；确认是否加入 `.gitignore`（里面只有 `_convert_report.json`/`_book_report.json`/`_repdf_report.json` 运行报告）。
3. **不要动** `.claude/skills/doc-ingest/` 下的 `mp_req_logger.py`、`render_pdfs.py`、`run_zlsdcg_sync.sh`、`setup_mp_intercept.sh`——这些 modification 在我接手前就存在，非本次改动。

## 4. 关键约定 / 坑（接手必读）

- **AI 会话跑脚本一律** `env -u PYTHONPATH /usr/bin/python3`，否则宿主 sitecustomize 让 `mkdir` 伪报 EEXIST。
- **不要例行全量同步**；`series_update.py` 默认增量，`--full` 仅排障用。
- `series_dates_build.py` 的 `write_module()` 会重写 `series_dates.py`；**已有条目日期只增不改**，勿手工改再跑全量覆盖。
- 日期表新条目的登记有「正文首行编号 == 文件名编号」校验；若新 PDF 首行编号不符（扫描件/异常导出）会被跳过，需人工补日期。
- `series_to_md.py` 的增量判定是「MD 存在且 `layout_rule` 一致」，**不是源 PDF 哈希**——因为源 PDF 会被我们自己重写，哈希必然漂移。
- `series_to_md.py` 已防御回读自家 PDF：丢弃 `写作日期：`、`原文配图（第 N 页）`、页码行。历史污染已从原始备份全量重建修净。
- `series_pdf_meta.json` 保存**原始 PDF 页数**，用于配图比例；`series_dates_build.py` 已改为只补不覆盖。删了这个文件会导致插图退化为文末堆叠。
- C++ 系列《孤苑白首二十年》连载已完结；Python《副教主倒灶》仍在连载，新编号流水由 `sync.py` → 资料库 → `series_update.py` 承接。
- 资料库 PDF 是唯一副本的红线仍然成立；覆盖只在有备份前提下做。

## 5. 验收命令（接手后跑一遍）

```bash
cd /Users/allenwywang/allen个人项目/project-zhou/scripts

# 幂等：应全部跳过
env -u PYTHONPATH /usr/bin/python3 series_update.py

# 关键产物计数
env -u PYTHONPATH /usr/bin/python3 - <<'EOF'
import re, fitz
from pathlib import Path
kb=Path('/Users/allenwywang/allen个人项目/历史学习资料/历史学习')
R=kb/'raw/articles/茶馆杂谈/系列'
print('MD', len(list(R.rglob('*.md'))))
bad=sum(1 for p in R.rglob('*.md')
        if re.search(r'https?://|__biz=|chksm=|原文配图（第|(?m)^写作日期：\d{4}', p.read_text(encoding='utf-8')))
print('MD 污染', bad)
arch=Path('/Users/allenwywang/allen个人项目/project-zhou/周老师茶馆历史文档')
pdf=img=0
for d in ('C++学习材料','Python学习材料'):
    for p in (arch/d).glob('*.pdf'):
        doc=fitz.open(str(p)); pdf+=1; img+=sum(len(pg.get_images()) for pg in doc); doc.close()
print('PDF', pdf, 'IMG', img)
EOF

bash -n .claude/skills/doc-ingest/scripts/run_lanzou_sync.sh
```

预期：`MD 1519 / MD 污染 0 / PDF 1478 / IMG 110`，`series_update.py` 日期新增 0、三处「未变跳过」。

## 6. 如果用户问「什么时候跑」

用户侧不需要记命令。每次走正常文档同步（`run_lanzou_sync.sh` 或 `chaguan-sync` skill）即自动完成系列管线；无新文章时几秒结束，有新文章约 1–3 分钟。
