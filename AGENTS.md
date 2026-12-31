# AGENTS.md — 茶馆杂谈文件同步项目

本文件为 AI 编程代理提供项目背景知识，读者对项目一无所知。**事实以代码为准**，本文须与代码现状同步。

> **体量预算**：Codex 项目指令链按 32KiB 合并截断（全局 ~5.2KB + 本文件 ≤27KB）。新增内容须同步压缩旧文，保证末尾 §9 红线不被静默截断；改完用 `wc -c AGENTS.md` 核对。

---

## 1. 项目概述

**目的**：归档茶馆内容到知识库 MD 与资料库 PDF。来源：坚果云共享页的蓝奏云文件（约半月人工触发一次，主链：下载→解压→PDF 伪装识别→转 MD→归档），另有微信公众号与 zlsdcg.com 个人站管线。

**核心痛点**：蓝奏云把 PDF 伪装成 `.exe`（头 `%PDF-`）绕过扫描；坚果云同 IP 3 次密码错误封禁；源页 JM/python/WP 三列同日重复，最新条目永远在最后一列。**运行环境**：硬编码 `/Users/allenwywang/...`，需 `chrome` 通道、`7z`、本机 `python3`。

## 2. 目录与文件清单

```
project-zhou/
├── .claude/CLAUDE.md           # Claude 入口指针，冲突以本文为准
├── .claude/skills/doc-ingest/  # 【核心技能】统管三管线；公众号管线脚本在此
├── scripts/                    # sync.py（蓝奏云主控 §5.1）；pdf_to_md/md_layout/test_md_layout（§4.5/§6）；
│   # naming/audit_dates/archive_pdfs/backup_to_external（§4.7/§4.8）；zlsdcg_*.py（§5.6/§5.7）；
│   # wechat_backscan_reminder.py（§5.8）；series_*.py（系列日期/MD/带图PDF/书稿/EPUB，§5.5）；
│   # pdf_assets.py（PDF 内嵌图抽取，两通道共用）/ pdf_aligned_md.py（图文对齐插回段落）/
│   # backfill_md_images.py（存量补图）（§4.5）；render_verify.py（渲染行溢出/空白页/守恒校验）/
│   # check_stock_layout.py（存量排版只读巡检）（§6）；
│   # fetch_jianguoyun/parse_html/download/extract.py（旧版分步调试用）
├── data/                       # 运行时数据（gitignore）：坚果云快照、zlsdcg_archive/、wechat_archive/（含 backscan_state.json）
├── progress.json               # 同步进度（唯一状态源，gitignore）
├── 茶馆杂谈文件同步/            # 下载产物（gitignore）：*.pdf / *.exe / *.zip / <uuid>
└── 周老师茶馆历史文档/          # 【项目资料库】PDF 归档目标（§4.7）；671MB 唯一副本，gitignore
```

**对外输出**：
- MD + `_qc_report.json` → `/Users/allenwywang/allen个人项目/历史学习资料/历史学习/raw/articles/茶馆杂谈/JM系列/`（常量 `MARKDOWN_DIR`）。**只放 `.md`、只收 JM**（python/外篇/WP 只进资料库），名 `YY.MM月-JMxxx-标题`。
- PDF → `周老师茶馆历史文档/`；外置盘 → 各盘 `周老师茶馆历史文档` 根（§4.8）。
- KB `茶馆杂谈/公众号直采/`（`YYYYMMDD_标题`，PDF 落资料库 `周先生的茶馆四代目/<年>/`）由**微信直采**（`doc-ingest`，source=`mp.weixin.qq.com`）与 **zlsdcg**（source=`zlsdcg.com`）**共用**，同文按「已存在即跳过」去重，**统计须按 frontmatter `source` 分开数**。

**依赖**：无 `pyproject.toml`，靠 `import`：`playwright`（本机 Chrome）、`pdfplumber`、`PyMuPDF`（`fitz`）、`7z`。

---

## 3. 运行时架构

坚果云登录页 → 快照 → 解析 → Playwright 下载 → 解压 → `.exe` 改名 → 转 MD（仅 JM）→ 归档 PDF（按发布年入资料库不覆盖），见 `sync.py`（§5.1）。

## 4. 关键约定（修改前必读）

### 4.1 条目行格式

统一格式：`<4位日期>更新：<名称>：<file_id>[  密码：<pwd>]`（例 `0526更新：JM1066 从冻省展开（1）：iW1o63qioede  密码：1066`）。
- file_id 字符类**含 `/`**（脏前缀 `/` 用 `lstrip('/')` 清，正则容错 `\/?`）；**名称可含半角冒号**（`python93:7`=编号 937）→ 贪婪 `.+`+`$`+MULTILINE，file_id 须 `i` 开头 ≥9 字符；`_entry_short_id` 去冒号拼数字。
- 行内 `<span class="hljs-…">` 与行尾闭合标签会截断正则漏末行：解析前先剥 `</?(code|pre|div|p)>`。
- 起点用 `>=`（非 `>`）：`find_last_date_line()` 取该日期**行号最大**出现行，不漏「最右列」。

### 4.2 进度锚点（同步状态机）

`progress.json` 唯一状态：`last_sync_date`（左边界）、`last_sync_full_date`、`last_sync_range`、`last_sync_count`、`total_downloaded`、`history[]`（字段固定）。**首次运行**须用户输入初始 `last_date`（如 `0624`）。`dl_failed > 0` **不推进锚点**：四个 `last_sync_*` 不变，只累计 `total_downloaded`、`history[]` 加带 `note` 记录，下次靠 §4.6 重试。

### 4.3 密码边界

- 坚果云页密码：`psw0528`（`sync.py` `PASSWORD`），**最多重试 3 次**（`MAX_PWD_ATTEMPTS = 3`），超限 `raise` 等介入，防 IP 封禁。
- 蓝奏云页密码：从条目解析，按条目传给下载。压缩包密码：**文件名所有数字拼接**（`JM1056.zip` → `1056`，`extract_password()`）。

### 4.4 `.exe` 伪装 PDF 检测

文件头前 5 字节 == `b"%PDF-"` → 改名 `.pdf`（`rename_exe_to_pdf()`），同名 `.pdf` 已存在则跳过不覆盖。用 `f.read(5)`（不用 `head -c 5`），`.exe` **绝不执行**（§7）。

### 4.5 文件名与 Markdown 头

- MD 文件名**优先 `namer(pdf_stem)`**（`YY.MM月-JMxxx-标题`，§4.7）；无 namer 退回 `re.sub(r'[\\/:*?"<>|]', '', pdf_stem)`。

**头部两种格式都受支持**（`scripts/md_layout.py` 与 KB `ops/scripts/format_chaguan_md.py` 同步实现，`RULE_VERSION = 2026-12-31.1`）：
- **YAML frontmatter**：存量实际格式，知识库 1172 个 JM MD **全部**是（`backfill_frontmatter.py` 后置补齐，§5.5）。
- **`>` 引用块**：`pdf_to_md.py` 转换器输出格式——H1 + 空行 + `> 来源：茶馆杂谈系列` + `> 原文件：<title>.pdf` + `---`。

**frontmatter 排版规则（spec §3.1 R1~R11 实现口径）**：
- **识别（R1/R2/R4）**：第一行 `strip()` 为 `---` 且其后有**独立成行**的 `---`（`line.strip()=='---'`，允许首尾空白；行中夹 `---` 不算）才算；**未闭合则整体按无 frontmatter 处理**。`body` 跳过紧随其后的空行。
- **逐字保留与守恒（R3/R6/R10）**：frontmatter 字段、顺序、`---` 分隔符与换行**逐字保留**（含两端分隔行原文，不删 `title:`）；与正文间补空行使 H1 前恰一空行。**frontmatter 字符不计入正文字符守恒**（`src_chars`/`dst_chars` 只算正文）。
- **H1（R9~R11）**：正文首行已有 H1（`# ` 开头）则保留、不重复插入；无 H1 才用 frontmatter `title:` 生成 `# <title>`（`title` 缺失回退 `title_from_filename`）。
- **正文 `---` 不吞（R5）**：frontmatter 结束后正文里的独立 `---` 作分隔线保留，**不被解析吞掉**。fm 路径头部 meta 只认 `META_RE`（来源/原文件/说明/备注/出处），正文其余 `>` 行作引用段排版。
- **兼容（R8）**：无 frontmatter 行为与 `2026-11-12.1` 完全一致；正文规则未改（行尾无终止标点拼接、有则断段；空行密度 >0.15 时原空行断段）。

**排版门禁与接口**：
- `layout(raw, name)` 返回**二元组 `(formatted, report)`**（非 dict），用 `_, report = ...` 取 `report["ok"]`。
- fm 门禁**比旧规则更严**：在正文字符守恒、有 H1、无三连空行之外，新增 **frontmatter 逐字保留**（`fm_out != fm_raw` 拒绝）；`src` 剥离口径修正为与 `dst` 同用 `body_chars()` 剥结构标记，修正旧源侧未剥正文 `> ` 致 JM514/JM945/JM1002 误判不守恒（非 fm 分支 `src` 保持原公式）。
- **「排版未生效」语义**：`formatted_text == raw_text and raw_ratio > 0.25`——防**排版链路被绕过**（输出==输入），物理行输入排版后输出≠输入正常放行。`pdf_to_md.py::_convert_light` 落盘前调 `layout()`，失败抛 `[LAYOUT-FAIL]` 不落盘（fail-close），另有 `md_content == raw_md and src_chars > 0` 断言兜底（无文本层交 QC）。
- 改规则**两侧同步 + bump `RULE_VERSION`**；`--no-format` 仅诊断；`JM系列/`、`公众号直采/` 按年分层，扫描必须递归 `rglob`。（历史 P0：旧规则只认 `>` 头，1172 个 fm 文件全被误判不守恒，同步链必中断，旧测试只报 5 个样本失败。）

**图片抽取与图文对齐（默认关闭，`--extract-images` 开启）**：
- 与排版门禁顺序：`pdf_to_md.py` 先跑 `layout()` 门禁，通过后追加图片引用，二者不冲突；抽取异常只 `[WARN]` 不阻断文本。图片落 MD 同级 `_assets/`。
- `pdf_aligned_md.py`：按 `get_image_info()` bbox 取图上方最近文本块作锚点，用**尾部片段**（归一化去空白/标点后长 30~2，<2 不匹配）行内包含匹配插到命中行后；无锚点（纯图页）或未命中 → 回退到「上一个锚点之后」，保持图在 PDF 中的相对次序（**不丢到文末**）。图号按**最终行序**重排。
- **锚点定位的三条约束**（缺一则图序错乱，2026-12-31 实测 JM4 踩过）：
  ① **单调递增**——本图锚点必须出现在上一张图锚点之后（前提：图在 PDF 的纵向顺序 == 锚点在 MD 的出现顺序，已用 JM4 验证）；
  ② **匹配在原始 body 上做**——不能在被插入过图行的列表里匹配；
  ③ **探针下限 2 字符**——「财经：」归一化后仅 3 字符，早期 >=4 的下限会让它匹配失败。
- 存量图序修正用 `backfill_md_images.py --rebuild`（先剥离现有图片引用行再按原文位置重建；不改正文文字）。
- `backfill_md_images.py`：存量补图，不改正文非空文字、已有图默认跳过（`--force` 重跑）、临时文件原子替换，**直接调对齐函数不过 `layout()`**，且会先滤掉空行（JM4/JM677 回填后正文仍是硬换行、fm 与 H1 无空行即源于此）。
- `pdf_assets.py`（**两通道共用**，`series_to_md.extract_images()` 委托它）：跳过 <80px 图、同 xref 只导一次、CMYK/alpha 转 sRGB；用 `fitz.Pixmap(doc, xref)` 解码，**不写 `/XObject` 裸流**。
- 实测基线（2026-12-31）：四代目 1856/2796 含图；**JM 源 PDF 仅 JM4、JM677 两篇含图**（MD 原 0% 是源无图，已补齐）；C++ 64/196 含图、91 图 ↔ MD 91 引用吻合；Python 5/1296 含图、7 图 ↔ 6 引用（缺 1 属无单篇 MD 的合订卷 `Python学习材料22-32.pdf`）。**不需要全量反刷**。

### 4.6 下载预检

`download_entries()` 先用 `_file_matches_short_id()` 短 ID 表匹配 `DOWNLOAD_DIR` 已有产物做 `[SKIP]` 预检，存在即跳过、**不启动浏览器**（勿绕过）。下载用单次点击 + context 级 `download` 监听（含中转页），`wait_for_timeout()` 泵事件并 `save_as`；勿恢复「空等 + 二次点击」或 `time.sleep`。

### 4.7 存档分工：知识库只放 MD，PDF 只进资料库

`archive_pdfs(namer=None)` 增量归档 `茶馆杂谈文件同步/*.pdf` 到资料库。`MARKDOWN_DIR`（`茶馆杂谈/JM系列/`）**只放 `.md`**，资料库只写 `.pdf`；两侧同 stem，`naming.py` 命名，`sync.py` 按条目日期传 `namer`。

**资料库分类（`classify_project_dest()`）**：`JM\d...` → `历史学习资料-YYYY/`（发布年由 `YY.MM月-` 推；`<=2020` 进 `历史学习资料-2020及以前`，与 KB 同名）；`python学习材料\d...`/`ptyhon学习材料\d...`（误拼）/`外篇\d...`/`WP\d...` → `Python学习材料/`（原名）；未识别前缀**不擅自分类**，仅外部归档 + `[WARN]`。判重按 JM 编号跨年度扫。

**JM 命名（`naming.py` 唯一事实源）**：`YY.MM月-JM<编号>-<文章名>`（无编号 `YY.MM月-JM早期文章-<文章名>`），编号不补零，标题仅清非法字符。`_file_matches_short_id()` 与 `audit_lint.parse_tea_filename` 兼容新旧名；双链由 Obsidian 维护。

**年月口径（编号递增年月不倒退）**：① 坚果云条目日期（首选，`build_entry_dates()` 倒推，禁拼当前年）；② 原批次年月（仅编号集中时采用，永不采信）；③ 缺口线性插值再全局强制单调；④ PDF `creationDate` 兜底；⑤ 新年献词记前一年 `YY.12月`，春节贺词记春节月。

`audit_dates.py` 守门（编号/年月倒挂、同编号多份、日期不符、正文编号笔误），**同步后必跑，非 0 需处理**。「同编号不同标题」非重复（如 JM143/JM146），同编号且正文逐字同才算副本。

同名 `.pdf` **跳过不覆盖**；不删源 PDF/`.zip`/`.exe`；`(copied, skipped)` 为**单目的地**口径。日期内容以 KB 为准：更新后反刷 PDF（核同文、改名不覆盖、重刷先备份，见 `references/pdf-archive-sync.md`）。

### 4.8 外置盘增量备份（手动）

源 `周老师茶馆历史文档/` 与两盘同名，必加 `--identity-map`（停用旧 `DIR_MAP`）和 `--backup` 资料库根：一号 `/Volumes/s01-5gbps/文档资料/project zhou/周老师茶馆历史文档`，二号 `/Volumes/My PSSD/文档资料/project-zhou/周老师茶馆历史文档`。改名/补档先跑 KB `ops/scripts/external_pdf_library_sync.py` 配平。忽略 `.DS_Store`/`._*`。SHA-256：缺失 `copy2`、相同跳过、**不同只报不覆盖**，extra 只报不删；复检缺失/差异非零退出；`--check` 只读；仅标准库。

---

## 5. 构建与运行命令

### 5.1 一键同步（默认推荐）
```bash
cd scripts
python3 sync.py                 # 从 progress.json 的 last_sync_date 续跑
python3 sync.py 0624            # 首次运行 / 强制指定起点
python3 sync.py --headless      # 后台跑（隐藏浏览器窗口）
```
9 步（与 log 编号一致）：1 抓页（密码重试与封禁保护）→ 2 解析 → 3 下载 → 4 解压 → 5 `.exe` 改名 → 6 转 MD（双引擎质检）→ 7 归档 PDF（只进资料库）→ 8 更新 progress.json → 9 完整性验证。

### 5.2 分步调试
```bash
cd scripts
python3 fetch_jianguoyun.py      # 只抓页面（旧脚本）
python3 parse_html.py            # 只解析 data/jianguoyun_page.html
python3 download.py 0624         # 只下载（参数为上次日期）
python3 extract.py               # 只解压 茶馆杂谈文件同步/ 压缩包
python3 archive_pdfs.py [--dry-run]  # 只归档 PDF（--dry-run 只列待拷贝）
python3 pdf_to_md.py [--auto|--mode light|medium|full]   # 默认 light（转换即排版）
```
`--no-format` 仅诊断；`medium`/`full` 降级到 light。

### 5.3 显式依赖
```bash
pip install playwright pdfplumber PyMuPDF
brew install p7zip               # 7z 命令，用于 .rar / .7z 及 zip fallback
```
现役 `channel="chrome"`（§7），无需另装 chromium。

### 5.4 外置盘备份（手动，需先挂载）
```bash
cd scripts
B="/Volumes/My PSSD/文档资料/project-zhou/周老师茶馆历史文档"  # 一号盘路径见 §4.8
python3 backup_to_external.py --identity-map --backup "$B"         # 增量同步 + 复检
python3 backup_to_external.py --identity-map --backup "$B" --check # 只读体检
```
退出码：`0` 一致；`1` 有 missing 或 different；`2` 未挂载。

## 5.5 定期同步标准流程（项目级 Skill）

用户说「同步一下」时加载 `.kimi-code/skills/chaguan-sync/`。`precheck.py`/`export_review.py`/`verify_fix.py` 做预检、导出比对、修复门禁，用 `env -u PYTHONPATH /usr/bin/python3`；判据见 `references/layout_review_rubric.md`。其后 `series_update.py` 做 C++/Python 日期、MD、带图 PDF、书稿与 EPUB 增量（原件留底见 `series_repdf.py`），**勿用 `--full` 例行重跑**，完整性用 `series_coverage_check.py` 核对。JM MD 落库须补 frontmatter：`backfill_frontmatter.py --apply`（已接入本链与个人站，失败 exit 5）。

### 5.6 zlsdcg.com 个人站管线（公众号日常归档**主通道**，全量归档，增量见 §5.7）

`scripts/zlsdcg_*.py`（数据 `data/zlsdcg_archive/`），**细则见 skill「管线 C」**。不变量：名 `YYYYMMDD_标题`（≤60 字）、同名加 `_wp<ID>`、PDF 同 stem、**不覆盖**；HTML 只解析不执行；落 `公众号直采/<年>/`、图 `../_attachments/`；发布前后跑 `zlsdcg_verify.py`、`zlsdcg_final_report.py`；HTML/MD 用 wapi venv，PDF/fitz 用 `env -u PYTHONPATH /usr/bin/python3`。

### 5.7 zlsdcg 增量重跑

细则与坑见 skill「管线 C」。
```
zlsdcg_fetch.py → zlsdcg_index_kb.py → zlsdcg_process.py --prepare → zlsdcg_compare.py
→ 语义复核 → zlsdcg_finalize_review.py → zlsdcg_publish.py --stage
→ zlsdcg_finalize_assets.py → zlsdcg_publish.py --publish
→ zlsdcg_render_pdfs.py → zlsdcg_verify.py → zlsdcg_final_report.py
```
- **判重以身份锚点**（wordpress_id/来源链接）为准；KB 副本裁尾块后哈希不等，站点 fuller 版会被正文比对误判「新增」。
- 排除清单 `zlsdcg_exclude.json`（现含「【黑木崖系列】」）命中判重复。引流尾块「更多交流，请关注小红圈/芥末圈」及配图不入正文（775 篇已由 `zlsdcg_backfill_trim.py` 回填）；改规则须 bump `trim_promo_tail.py` 的 `RULE_VERSION` 才重判。
- 沿用上一轮语义复核须核 status/nearest path/similarity/正文哈希，差异项重核标 `carried_over_from`；批次与决定 ID 集全同（`semantic_batches/batch-*.json` ↔ `review_decisions/semantic-*.json`）；每轮存 `history/<日期>/`。
- **发布后勿单跑 `zlsdcg_finalize_review.py`**（会把新发布改判重复）：整链重跑或先从 `history/<日期>/review_decisions.json` 恢复。`zlsdcg_verify.py` 是子集校验，含上轮已发布正常。

### 5.8 增量锚点与判重自检

- `zlsdcg_increment.py`：锚点 `data/zlsdcg_archive/increment_state.json`（`known_ids`）；新 id 进 `review_scope.json` 人工批，历史帖机器判/沿用上轮；首次全算新增。
- `zlsdcg_finalize_review.py` 沿用顺序：正文精确 → 身份锚点 → `evidence_path`（适配年份迁移）→ 同标题 KB 副本 → uncertain（不发）。
- `zlsdcg_dedup_guard.py`：对 `dedup_baseline.json`，`duplicate_exact` 跌 >5% 或 `review_*` 涨 >30% 即 `[FAIL]` 阻断 prepare（exit 5，`--accept` 更新基线），防外链→wikilink 改写使精确重复静默降级。
- `wechat_backscan_reminder.py`：只读提醒钩子（30 天一次、35 天窗口），不阻断、不抓包。

### 5.9 微信管线（30 天人工回扫）

细则见 skill「管线 B」；**必带 `DOC_INGEST_WORKDIR=<项目根>`**（否则读 `~/.doc-ingest` 旧数据）。递归扫 `<年>/*.md`、图 `../_attachments/`、已存在判定递归；渲染前后跑 skill 内 `wechat_render_guard.py`（曾重复写 1062 篇）。直抓失败用 `wechat_clip_fallback.py`（剪藏兜底，纯文字）补。

---

## 6. 测试与质检

无 pytest/unittest 测试目录（`test_md_layout.py` 是独立脚本）。质检四种形态：

1. **PDF → MD 双引擎交叉质检**（`_compare_pages`：`pdfplumber`+`PyMuPDF` 逐页比字符）：`diff_ratio > 0.15` → `warn`，单侧无文本/纯图页 → `error`，落 `_qc_report.json`。**历史补档仍有警告。**
2. **排版回归测试**（`test_md_layout.py`）：比对两侧 `RULE_VERSION`、输出与门禁结论，跑黄金/负例（跳过排版/掉字/缺 H1/连空行 + frontmatter 专项：未闭合、正文 `---`、物理行原样输出、篡改 fm）。
   - **存量回归三项口径**：① `format_markdown(t)==t`（且 `kb.format_text(t,name)==t`）**且** ② `layout()` 门禁通过（返回**二元组**，`_, report = md_layout.layout(t, name)` 后判 `report["ok"] is True`）**且** ③ 两侧格式化输出一致且门禁结论一致。只增不删样本（7 个存量样本含原 5 个均过）。
   - **实测**：**117 项全绿**（加专项后改造前 RED 116 项失败 46 项）。改任一侧排版规则后必跑，非 0 不得同步。
3. **存量只读巡检**（`check_stock_layout.py`）：递归扫 KB `JM系列/**/*.md` 跑 `layout()` 判 `report["ok"] is True`，**只读不写文件**；输出 `RULE_VERSION`、失败清单（最多 50 条）与通过/失败数，退出码 0=全过、1=有失败、2=目录不存在。命令：`cd scripts && env -u PYTHONPATH /usr/bin/python3 check_stock_layout.py`。
   - **实测**：`通过 1172 / 失败 0`，存量 sha1 实施前后 `diff` 无输出（**零改写**）。
   - **`format_markdown(t)==t` 实测 1169/1172（非 1172/1172）**。3 个例外：`19.12月-JM4-从三张专访来拼图.md`、`24.03月-JM677-核心竞争力.md`（补图后正文仍硬换行、fm 与 H1 间无空行、末尾无换行）、`21.10月-JM273-你明知内涵但也不好办.md`（H1 后孤立 `---` 加三连换行）。三者**门禁通过且二次幂等**，但不原样相等——「不改存量文件」优先于「原样幂等」，不得为凑数改写。
4. **渲染输出校验**（`render_verify.py`）：查 PDF 成品 ① **行溢出**（行 bbox 超页界 → 视觉裁剪）② **空白页** ③ **字符守恒**（`--source` 源 MD 探针在文本层）。`zlsdcg_render_pdfs.py` 已接入 `verify_pdf()`，**不过不落盘**（丢临时文件）。依据：xhtml2pdf 无真回流会「文本可提取、页数对但视觉硬截断」，仅 bbox 比对能查出。用法：`python3 render_verify.py <pdf> [--source <md>]`，exit 0=过、1=缺陷。

**最低验证**（AI 会话 Python 加 `env -u PYTHONPATH /usr/bin/python3`，§7.6）：
```bash
cd scripts
python3 -c "import extract, parse_html, fetch_jianguoyun, download, pdf_to_md, archive_pdfs, naming, audit_dates, sync, md_layout"
python3 test_md_layout.py   # 排版回归（改规则必跑）
python3 check_stock_layout.py   # 存量只读巡检
python3 pdf_to_md.py --auto <small_test_dir>  # 走一遍转换
```

---

## 7. 安全与合规要点（不可退让）

- **封禁护栏**：`MAX_PWD_ATTEMPTS = 3` 超限 `raise`；**绝不运行 `.exe`**（均伪装 PDF，先 `read(5)==b"%PDF-"` 判别）；**状态标记 ASCII** `[OK]`/`[FAIL]`/`[WARN]`（GBK 防崩）；**路径硬编码**勿抽参数（改须同步 `sync.py`/`pdf_to_md.py`/`download.py`/`extract.py`）；保留 `channel="chrome"`。

### 7.6 AI 会话跑脚本必须清 PYTHONPATH

宿主经 `PYTHONPATH` 注入 `sitecustomize.py` patch `mkdir`（已存在目录伪报 `FileExistsError`）且其 `python3` 常缺依赖。AI 会话统一 `env -u PYTHONPATH /usr/bin/python3 <script>`（3.9.6 依赖齐，用户终端不用包装）；这是环境差异，**勿改 `mkdir`**。

---

## 8. 常见调试指引

故障定位见 `.kimi-code/skills/chaguan-sync/references/troubleshooting.md`（含存量标定基线，改阈值前必读）。

---

## 9. 修改时的红线

- **不要改动** file_id 正则 `r'^(\d{4}更新)[：:](.+)[：:]\s*(\/?i[a-zA-Z0-9/]{8,})(?:[：:\s]*密码[：:]([a-zA-Z0-9]+))?\s*$'` 的字符类 `[a-zA-Z0-9/]`。
- **不要把** `find_last_date_line` 的 `max(...) by line_no` 改成按出现位置，或把 `>= start_line` 改回 `>`。
- **不要删除** `rename_exe_to_pdf()` 调用（`convert_batch()` 只 glob `*.pdf`）；**不要**绕过 `[SKIP]` 下载预检、移除 `channel="chrome"`、增删 `progress.json.history` 字段名。
- **不要**绕过 `_file_matches_short_id()` 前缀表 `{"JM": ["JM"], "WP": ["外篇","WP"], "python": ["python学习材料","ptyhon学习材料"]}`（`ptyhon` 是 python904 误拼变体）。
- **不要**让 `archive_pdfs()` 覆盖同名 PDF、放 PDF 进 `MARKDOWN_DIR`、往资料库写 `.md`、改回双目的地或改动 `classify_project_dest()` 分类（§4.7）；**不要**让 JM 名退回 `YYYY年MM月_`/`JMxxx 标题` 或让 python/外篇/WP 进 `MARKDOWN_DIR`。
- **不要**让 `backup_to_external.py` 覆盖不同内容文件、删 extra、自动建根目录或挂定时任务（保持未挂载 exit 2、手动跑），**不要改** `DIR_MAP`。
- **不要移除** `pdf_to_md.py::_convert_light` 的 `md_layout.layout()` 调用、门禁判断、`md_content == raw_md` 断言，或把 `do_format` 默认改 `False`（`--no-format` 仅诊断）。
- **不要单侧修改排版规则**：`scripts/md_layout.py` 与 KB `ops/scripts/format_chaguan_md.py` 必须两侧同步改并同步 bump `RULE_VERSION`。
- **不要把 frontmatter 字符计入正文字符守恒**（`src_chars`/`dst_chars` 两侧先剥 fm 只算正文）。
- **不要在 frontmatter 解析里吞掉正文里的 `---` 分隔线**（未闭合按无 fm 处理；结束后的正文 `---` 必须保留）。
- **不要为了让测试变绿而放宽门禁**（Anti-goal A1：禁放宽守恒口径、删样本或放行失败），也不要为凑 `format_markdown(t)==t` 改写存量 1172 个无 git 保护 MD（§6 的 3 个例外门禁均过）。
- **不要移除** `zlsdcg_render_pdfs.py` 的 `verify_pdf()` 或改成失败仍落盘；**不要移除** `render_inline` 的 wiki 链接处理（`[[路径]]`/`[[路径|别名]]` → 显示名，KB 有 4919 处）。
- **不要**把 `--extract-images` 默认改开启；**不要**让 `pdf_assets.extract_images()` 写 `/XObject` 裸流（须 `fitz.Pixmap` 解码）。
- **不要**把 `pdf_aligned_md.py` 锚点改回「整块相等」（须尾部片段匹配）或图号改抽取顺序（须最终行序）；**不要**让 `backfill_md_images.py` 改正文文字、去掉幂等跳过或去掉原子替换。
- **不要**去掉 `pdf_aligned_md.py` 的锚点**单调递增约束**（`start_after`）——重复锚点文本（JM4 的「中国经济周刊：」出现三次）会让图序错乱；**不要**把锚点匹配放回被插入过图行的列表里；**不要**把探针长度下限调回 >=4（「财经：」仅 3 字符）。
- **不要删** `zlsdcg_finalize_review.py`「同 wordpress_id / 链接在 KB → 判重复」；**不要在** `zlsdcg_verify.py` 写死源站总数（读 `fetch_report.json` `fetched_total`）；**不要**连跑 `zlsdcg_download_assets.py` 与 `zlsdcg_finalize_assets.py`；KB 扫描须递归 `rglob`。
- **不要**让公众号 `trim_promo_tail.py` / 渲染改个人站 MD（`公众号直采/` 共用，公众号侧只处理 `source=mp.weixin.qq.com`）。
- **不要**未经用户指定并二次确认跑全量同步：个人站 `run_zlsdcg_sync.sh prepare|publish`，微信仅 `fetch --since-days 35`（无 `--since-days`/`--full` 拒绝），蓝奏云 `run_lanzou_sync.sh`。
- **不要**让 `wechat_backscan_reminder.py` 抓包/改系统状态（禁 subprocess/hosts/微信/证书）、把其失败当同步失败（只 `[WARN]` 不 exit）、把状态损坏/时间在未来判未到期、日常设 `WECHAT_BACKSCAN_STATE_FILE`。

---

## 10. 版本/状态速览

主推 `sync.py`（light 转换即排版，单目的地归档，手动外置盘备份，排版 `RULE_VERSION=2026-12-31.1`）。历史补档有纯图页 QC 警告但原版 PDF 完整；10 处正文编号笔误为稳态。zlsdcg 2026-12-30 增量轮（源 2716、复核 693、新增 20）0 问题（主通道非全量快照）；微信 2026-12-30 轮（35 天 70 篇、新增 60、未归类 0）。

---

## 11. 完整性验证

`sync.py` 步骤 9 `verify_completeness()` 查 `last_date`~`latest_date`：5 状态 `ok`/`needs_convert`/`needs_unzip`/`needs_rename`/`missing`；短 ID 映射真实前缀；`_detect_sequence_gaps()` 查 JM/WP/python 连续性（只查锚点含前序边界到 `latest_date` 新增，**不扫全库**，**每次同步都查**）；报告 `data/completeness_report.json`（`by_status`/`missing`/`sequence_gaps`）。补跑 `missing`：补下→解压改名转 MD→复跑 0 缺失。
