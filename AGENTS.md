# AGENTS.md — 茶馆杂谈文件同步项目

本文件为 AI 编程代理提供项目背景知识，读者对项目一无所知。**事实以代码为准**，本文须与代码现状同步。

> **体量预算**：Codex 项目指令链按 32KiB 合并截断（全局 ~5.2KB + 本文件 ≤27KB）。新增内容须同步压缩旧文，保证末尾 §9 红线不被静默截断；改完用 `wc -c AGENTS.md` 核对。

---

## 1. 项目概述

**目的**：归档茶馆内容到知识库 MD 与项目资料库 PDF。常规来源是坚果云共享页中的蓝奏云文件（约每半月人工触发），另有微信公众号与 zlsdcg.com 个人站管线。蓝奏云流程：下载 → 解压 → PDF 伪装识别 → 转 Markdown → 归档。

**核心痛点**（决定很多"怪异"设计）：蓝奏云下载把 PDF 伪装成 `.exe`（文件头 `%PDF-`）绕过扫描；坚果云同 IP 累计 3 次密码错误即封禁；源页参数分三列（JM / python / WP），同一日期多列重复，最新条目永远在最后一列。

**运行环境**：硬编码 macOS 路径，仅本机 `/Users/allenwywang/...` 可用。前提：`chrome` 通道、Homebrew `7z`、本机**只有 `python3`**。

## 2. 目录与文件清单

```
project-zhou/
├── .claude/CLAUDE.md           # Claude 入口指针，不承载事实；冲突以本文为准
├── .claude/skills/doc-ingest/  # 【核心技能】统管三管线；公众号管线脚本在此（~/.claude/skills/doc-ingest 为其软链）
├── scripts/                    # sync.py（蓝奏云主控，§5.1）；pdf_to_md/md_layout/test_md_layout（§4.5/§6）；
│                                # naming/audit_dates/archive_pdfs/backup_to_external（§4.7/§4.8）；
│                                # zlsdcg_*.py（§5.6/§5.7）；wechat_backscan_reminder.py（§5.8）；
│                                # series_*.py（C++/Python 系列日期/MD/带图PDF/书稿/EPUB/增量链，§5.5）；
│                                # fetch_jianguoyun/parse_html/download/extract.py（旧版，分步调试用）
├── data/                       # 运行时数据（gitignore）：坚果云页快照、zlsdcg_archive/、wechat_archive/（含 backscan_state.json，§5.8）
├── progress.json               # 同步进度（唯一状态源，gitignore）
├── 茶馆杂谈文件同步/            # 下载产物（gitignore）：*.pdf / *.exe / *.zip / <uuid>
└── 周老师茶馆历史文档/          # 【项目资料库】PDF 归档目标（§4.7）；671MB 唯一副本，gitignore 不入仓
```

**对外输出**（仓库外）：
- Markdown + `_qc_report.json` → `/Users/allenwywang/allen个人项目/历史学习资料/历史学习/raw/articles/茶馆杂谈/JM系列/`（常量 `MARKDOWN_DIR`，与「公众号直采/」平行）。**只放 `.md` 不放 PDF**，**只收 JM 系列**（python/外篇/WP 只归档资料库），文件名 `YY.MM月-JMxxx-标题`（§4.7）。
- PDF 归档副本 → 仓库内 `周老师茶馆历史文档/`；外置盘（两盘）→ 各盘 `周老师茶馆历史文档` 资料库根（非仓库镜像，§4.8）。
- 知识库 `茶馆杂谈/公众号直采/`（`YYYYMMDD_标题` 命名，PDF 同 stem 落资料库 `周先生的茶馆四代目/<年>/`）由**两条管线共用**：微信公众号直采（skill `doc-ingest`，source 为 `mp.weixin.qq.com`）与 zlsdcg 个人站（§5.6，source 为 `zlsdcg.com`）。两源常有同一篇文章，靠"目标文件已存在即跳过"去重，因此**统计该目录必须按 frontmatter `source` 分开数**。

**依赖**：无 `pyproject.toml`，靠脚本 `import` 自描述：`playwright`（本机 Chrome）、`pdfplumber`、`PyMuPDF`（`fitz`）、`7z`。

---

## 3. 运行时架构

坚果云登录页 → 快照 → 解析 → Playwright 下载蓝奏云 → 解压 → `.exe` 改名 → 转 MD（仅 JM）→ 归档 PDF（按发布年入资料库，增量不覆盖）。实现在 `sync.py`（步骤见 §5.1）。

## 4. 关键约定（修改前必读）

### 4.1 条目行格式

所有输入源（坚果云 HTML、本地 txt）同一种格式：`<4位日期>更新：<名称>：<file_id>[  密码：<pwd>]`
（例 `0526更新：JM1066 从冻省展开（1）：iW1o63qioede  密码：1066`）

- file_id 字符类**包含 `/`**：坚果云 HTML 偶发在 file_id 前加脏字符 `/`，解析后 `lstrip('/')` 清理，前缀再容错 `\/?`。
- **名称可含半角冒号**（如 `JM:1074`，甚至数字中间夹冒号 `python93:7` = 编号 937）：正则用贪婪 `.+` + 行尾 `$` 锚定 + MULTILINE，配合 file_id 必须以 `i` 开头且 ≥9 字符，让引擎停在正确的 file_id 上；匹配侧 `_entry_short_id` 把冒号去掉拼接数字归一（2026-11-30）。
- **解析清洗**：行内 `<span class="hljs-…">` 与行尾闭合标签（`</code></pre>` 等）都会截断条目正则——最新条目永远在 code 块**末行**，末行带闭合标签会被整个漏掉（2026-11-30 修复：解析前剥离 `</?(code|pre|div|p)>`）。
- 起点过滤用 `>=`（**不是** `>`）：`find_last_date_line()` 取该日期在所有出现中**行号最大**的那一个作起点，保证"上一日当天最右列"那条不漏。

### 4.2 进度锚点（同步状态机）

`progress.json` 是唯一的同步状态：`last_sync_date`（4 位月日，下次同步的左边界）、`last_sync_full_date`、`last_sync_range`、`last_sync_count`、`total_downloaded`、`history[]`（字段固定，下游人工复盘依赖）。**首次运行**必须由用户输入初始 `last_date`（如 `0624`），之后 `sync.py` 自动接管。

**下载失败不推进锚点**（2026-11-12）：`dl_failed > 0` 时四个 `last_sync_*` 字段保持原值，只累计 `total_downloaded`，`history[]` 追加带 `note` 记录（字段名不变）；下次由 §4.6 预检只重试失败条目。

### 4.3 密码边界

- 坚果云页密码：`psw0528`（`sync.py` 顶部 `PASSWORD`）。**最多重试 3 次**（`MAX_PWD_ATTEMPTS = 3`），超过就 `raise` 停下来等用户介入，避免触发 IP 封禁延长。
- 蓝奏云分享页密码：从条目里解析，按条目传给下载请求。
- 压缩包密码：**文件名中的所有数字拼接**（如 `JM1056.zip` → `1056`），逻辑在 `extract_password()`。

### 4.4 `.exe` 伪装 PDF 检测

文件头前 5 字节 == `b"%PDF-"` → 重命名为 `.pdf`（`rename_exe_to_pdf()`）；已存在同名 `.pdf` 时**跳过不覆盖**。

检查必须用 Python **`f.read(5)`**，**不要用 `head -c 5` 命令替代**；碰到 `.exe` 一律先这样判别，**绝不执行**（§7.2）。

### 4.5 文件名与 Markdown 头

- 输出 MD 文件名**优先用 `namer(pdf_stem)`**（`YY.MM月-JMxxx-标题`，§4.7）；无 namer 或返回 None 时退回 `re.sub(r'[\\/:*?"<>|]', '', pdf_stem)` 清理原名。
- MD 头固定（`<title>`=PDF stem）：H1 标题 + 空行 + `> 来源：茶馆杂谈系列` + `> 原文件：<title>.pdf` + `---`（见 `pdf_to_md.py`）。

**正文排版（2026-11-12 起，转换即排版）**：
- 规则在 `scripts/md_layout.py`：行尾无终止标点与下一行拼接、有终止标点断段；空行密集（OCR/已排版型）时原空行即段落边界。
- `pdf_to_md.py::_convert_light` 在 `write_text()` **之前**调 `md_layout.layout()`。门禁四项（字符守恒/有 H1/无三连空行/物理行不得原样输出）**失败抛 `[LAYOUT-FAIL]` 不落盘**（fail-close）。
- 知识库侧 `ops/scripts/format_chaguan_md.py` 同规则，`test_md_layout.py` 逐例比对，`RULE_VERSION` 一致；**改规则两侧同步 + bump 版本号**。
- **年份分层（2026-12-02）**：`JM系列/`、`公众号直采/` 按年分子目录；新 MD 按命名年份归入，扫描必须递归 `rglob`。
- `--no-format` 仅供诊断。增强标记（`##`/`>`）属人工语义判断，不纳入自动转换。

### 4.6 下载预检

`download_entries()` 先做 `[SKIP]` 存在性预检：复用 `_file_matches_short_id()` 短 ID 表匹配 `DOWNLOAD_DIR` 中已有产物，存在即跳过、**不启动浏览器**（边界日不重复下载的保障，勿绕过）。

**下载实现**：单次点击 + context 级 `download` 监听（含中转新页面），`page.wait_for_timeout()` 泵事件并 `save_as`；勿恢复「空等 + 二次点击」或用 `time.sleep`。

### 4.7 存档分工：知识库只放 MD，PDF 只进资料库

`archive_pdfs(namer=None)` 把 `茶馆杂谈文件同步/*.pdf` 增量归档到项目资料库。**知识库 `MARKDOWN_DIR`（茶馆杂谈/JM系列/）只放 `.md`**（`pdf_to_md` 写），**不收 PDF**（2026-11-12 规则，此前并排的 94 个 PDF 已清空）。两侧同 stem：`xx.md`（知识库）↔ `xx.pdf`（资料库）。命名由 `scripts/naming.py` 生成，`sync.py` 按条目日期传 `namer`。

**项目资料库 `周老师茶馆历史文档/`（PDF 唯一归属地）**：
- `JM\d...` → `历史学习资料-YYYY/`（YYYY = 发布年，由新命名 `YY.MM月-` 推出，非当前年）；`<=2020` 进 `历史学习资料-2020及以前`。文件名与知识库一致（2026-11-12 起两侧同名）
- `python学习材料\d...` / `ptyhon学习材料\d...`（误拼变体）/ `外篇\d...` / `WP\d...` → `Python学习材料/`（沿用原名）
- 其他未识别前缀**不擅自分类**：仅外部归档 + `[WARN]` 等人工确认
- 判重按 JM 编号跨全部年度目录扫描，改日期换目录不重复入库

**JM 命名规则（`scripts/naming.py`，唯一事实源）**：有编号 `YY.MM月-JM<编号>-<文章名>`，无编号 `YY.MM月-JM早期文章-<文章名>`；编号不补零；标题保留原文，仅清文件系统非法字符。`_file_matches_short_id()` 兼容下载原名与知识库新名；知识库双链由 Obsidian 自动维护；`audit_lint.parse_tea_filename` 兼容新旧两种文件名。

**年月怎么定（`YY.MM`）**——**JM 编号顺序第一优先**，编号递增时年月不得倒退：① 坚果云条目日期（首选，`build_entry_dates()` 倒推，禁止拼当前年）；② 原批次年月（仅编号集中时采用，永不采信）；③ 缺口按编号线性插值再全局强制单调；④ PDF `creationDate` 仅兜底；⑤ 献词：新年献词记前一年 `YY.12月`，春节贺词记春节所在月。

`scripts/audit_dates.py` 是这条规则的守门脚本（编号/年月倒挂、同编号多份、与坚果云不符、正文内嵌编号笔误），**同步后跑一次，退出码非 0 即需处理**。「同编号、不同标题」= 两篇不同文章（如 JM143 别做投枪 / JM146 愚公移山），**不是重复**；只有同编号且正文逐字相同才算重复副本。

**通用约定**：同名 `.pdf` **跳过不覆盖**（幂等）；不删源 PDF 与 `.zip`/`.exe` 残留；**归档只写 PDF，资料库不生成 `.md`**；`(copied, skipped)` 是**单目的地**口径。

**日期内容以 KB 为准**：更新后反刷 PDF（核同文、改名不覆盖、重刷先备份；细则 `references/pdf-archive-sync.md`）。

### 4.8 外置盘增量备份（手动执行）

源为 `周老师茶馆历史文档/`。两盘已与源同名，必加 `--identity-map`（停用旧 `DIR_MAP` 的 `历史学习材料*` 改名，否则误报差异）及 `--backup` 资料库根：一号 `/Volumes/s01-5gbps/文档资料/project zhou/周老师茶馆历史文档`，二号 `/Volumes/My PSSD/文档资料/project-zhou/周老师茶馆历史文档`。改名/补档先跑 KB 侧 `ops/scripts/external_pdf_library_sync.py` 配平。

**忽略**：`.DS_Store` 与 `._*` AppleDouble 文件——不参与比对、不计 extra、不删。

**行为约定**：SHA-256 比对，缺失 `copy2`、相同跳过、**不同只报不覆盖**；extra 只报不删。同步后复检，缺失/差异非零退出；`--check` 只读。未挂载 exit 2。红线见 §9。仅标准库。

---

## 5. 构建与运行命令

### 5.1 一键同步（默认推荐）
```bash
cd scripts
python3 sync.py                 # 从 progress.json 的 last_sync_date 续跑
python3 sync.py 0624            # 首次运行 / 强制指定起点
python3 sync.py --headless      # 后台跑（隐藏浏览器窗口）
```
行为（9 步，与运行时 log 编号一致）：1 抓页（含密码重试与封禁保护）→ 2 解析 → 3 下载 → 4 解压 → 5 处理 `.exe` 伪装 → 6 转 MD（双引擎质检）→ 7 归档 PDF（只进资料库）→ 8 更新 progress.json → 9 完整性验证。

### 5.2 分步调试（适合失败时排查）

```bash
cd scripts
python3 fetch_jianguoyun.py      # 只抓页面（旧脚本）
python3 parse_html.py            # 只解析 data/jianguoyun_page.html
python3 download.py 0624         # 只下载（接受上次日期作参数）
python3 extract.py               # 只解压 茶馆杂谈文件同步/ 下的压缩包
python3 archive_pdfs.py [--dry-run]  # 只归档 PDF（--dry-run 只列待拷贝）
python3 pdf_to_md.py [--auto|--mode light|medium|full]   # 默认 light（转换即排版）
```
`--no-format` 仅诊断用；`medium`/`full` 当前降级到 light（预留接口）。

### 5.3 显式依赖
```bash
pip install playwright pdfplumber PyMuPDF
brew install p7zip               # 7z 命令，需用于 .rar / .7z 以及 zip fallback
```
`playwright install chromium` 可选——现役用 `channel="chrome"`（§7.5）。

### 5.4 外置盘备份（手动，需先挂载外置盘）

```bash
cd scripts
B="/Volumes/My PSSD/文档资料/project-zhou/周老师茶馆历史文档"  # 一号盘路径见 §4.8
python3 backup_to_external.py --identity-map --backup "$B"         # 增量同步 + 复检
python3 backup_to_external.py --identity-map --backup "$B" --check # 只读体检
```
退出码：`0` 一致；`1` 有 missing 或 different；`2` 外置盘未挂载或备份根缺失（详见 §4.8）。

## 5.5 定期同步的标准执行流程（项目级 Skill）

`.kimi-code/skills/chaguan-sync/` 是定期同步标准入口；用户说「同步一下」时加载。其 `precheck.py`、`export_review.py`、`verify_fix.py` 负责预检、导出比对材料、修复门禁，均需 `env -u PYTHONPATH /usr/bin/python3`；语义判据见该 skill 的 `references/layout_review_rubric.md`。

`sync.py`/skill 流程结束后由 `scripts/series_update.py` 做 C++/Python 两系列的日期、MD、带图 PDF、书稿与 EPUB 增量（新 PDF 原件登记式留底见 `series_repdf.py`）；**不要用 `--full` 例行重跑**；系列入库完整性用 `scripts/series_coverage_check.py` 核对（源 vs 库逐编号比对）。

### 5.6 zlsdcg.com 个人站管线（茶馆公众号日常归档**主通道**，全量归档，增量见 §5.7）

入口 `scripts/zlsdcg_*.py`，数据与报告在 `data/zlsdcg_archive/`。**流程与细则见 skill「管线 C」**。不变量：命名 `YYYYMMDD_标题`（≤60 字）、同名加 `_wp<ID>`、PDF 同 stem、**不覆盖既有归档**；原始 HTML 只解析不执行；发布落 `公众号直采/<年>/`，图片引用写 `../_attachments/`；发布前后跑 `zlsdcg_verify.py` 与 `zlsdcg_final_report.py`；HTML/MD 用 wapi venv，PDF/fitz 用 `env -u PYTHONPATH /usr/bin/python3`。

### 5.7 zlsdcg 增量重跑（站点新增文章后重跑同一条链）

脚本与 §5.6 同一批，**操作细则与四个坑见 skill「管线 C」**。

```
zlsdcg_fetch.py → zlsdcg_index_kb.py → zlsdcg_process.py --prepare → zlsdcg_compare.py
→ 语义复核 → zlsdcg_finalize_review.py → zlsdcg_publish.py --stage
→ zlsdcg_finalize_assets.py → zlsdcg_publish.py --publish
→ zlsdcg_render_pdfs.py → zlsdcg_verify.py → zlsdcg_final_report.py
```

**判重以身份锚点为准**（同一 wordpress_id / 来源链接），正文比对只用于判断是否需要重新收录——知识库副本被后处理（如裁掉引流尾块）后正文哈希不再相等，站点侧 fuller 版本会被误判成"新增"。

**排除清单**（`scripts/zlsdcg_exclude.json`）：按标题关键词排除不入库文章，命中即判重复、不进发布清单。现含「【黑木崖系列】」。

**引流尾块**：文末「更多交流，请关注小红圈/芥末圈」**及其配图**不入正文（存量 775 篇用 `scripts/zlsdcg_backfill_trim.py` 回填）；改规则要 bump `trim_promo_tail.py` 的 `RULE_VERSION`，否则旧文件不再重判。

**语义复核可沿用上一轮判定**，但必须机械核验证据一致（status / nearest path / similarity / 正文哈希），差异项单独复核并在 decision 标注 `carried_over_from`；批次与决定文件 ID 集须完全相同（`semantic_batches/batch-*.json` ↔ `review_decisions/semantic-*.json`）。每轮关键产物复制到 `data/zlsdcg_archive/history/<日期>/`；只同步新增与判重自检见 §5.8。

**发布后不要单独重跑 `zlsdcg_finalize_review.py`**（它按知识库现状判"已归档"，会把刚发布的文章改判为重复）：要重跑就整链重跑，或先从 `history/<日期>/review_decisions.json` 恢复发布时状态。`zlsdcg_verify.py` 是子集校验，清单里含上一轮已发布项属正常。

### 5.8 增量锚点与判重自检（个人站只同步新增）

- `scripts/zlsdcg_increment.py`：锚点 `data/zlsdcg_archive/increment_state.json`（`known_ids`）。站内文章 id 不在锚点里即「新增」，只有新增帖进人工复核批次（`review_scope.json`）；历史帖走机器判定或沿用上轮决定。首次运行全部算新增（与旧行为一致）。
- `scripts/zlsdcg_finalize_review.py` 承接上轮判定的顺序：正文精确命中 → 身份锚点 → 上轮 `evidence_path`（文件被年份分层迁移时按文件名/标题重新定位）→ 同标题知识库副本；都落空才判 uncertain（保守保留，不发布）。
- `scripts/zlsdcg_dedup_guard.py`：比对本轮与基线 `dedup_baseline.json` 的 status 分布，`duplicate_exact` 跌超 5% 或 `review_*` 涨超 30% 即 `[FAIL]` 阻断 prepare（退出码 5；确认无误用 `--accept` 更新基线）。知识库批量改写（如外链→wikilink）会让精确重复静默降级，靠它拦住。
- 微信遗漏回扫提醒 `scripts/wechat_backscan_reminder.py`：只读钩子，每 30 天提醒一次（35 天窗口），**不阻断同步、不自动抓包**。

### 5.9 微信管线（30 天人工回扫）

脚本与细则见 skill「管线 B」；**必须带 `DOC_INGEST_WORKDIR=<项目根>`**（否则读 `~/.doc-ingest` 旧数据，对账全错）。公众号直采目录已按年分层（§4.5），微信侧脚本一律递归扫 `<年>/*.md`、图片引用 `../_attachments/`；「已存在」判定必须递归，渲染前后跑 skill 内 `wechat_render_guard.py`（曾重复写入 1062 篇）。直抓失败的少数篇用 `wechat_clip_fallback.py`（腾讯文档剪藏兜底，仅纯文字无图）补回。

---

## 6. 测试与质检

无 pytest/unittest 测试目录（`test_md_layout.py` 是独立回归脚本）。质检两种形态：

1. **PDF → Markdown 双引擎交叉质检**（`_compare_pages`，`pdfplumber` + `PyMuPDF` 逐页比字符数）：`diff_ratio > 0.15` → `warn`；一侧无文本/纯图片页 → `error`；结果落 `_qc_report.json`。**历史补档仍有警告。**
2. **排版回归测试**（2026-11-12 起）：`test_md_layout.py` 比对两份规则实现的输出、门禁结论与 `RULE_VERSION`，并验证存量已排版文件幂等；含排版被跳过/掉字/缺 H1/连续空行四类负例。改 `md_layout.py` 或知识库侧 `format_chaguan_md.py` 后必跑，非 0 不得同步。

**修改脚本时的最低验证**：
```bash
cd scripts
python3 -c "import extract, parse_html, fetch_jianguoyun, download, pdf_to_md, archive_pdfs, naming, audit_dates, sync, md_layout"
python3 test_md_layout.py   # 排版回归：双份一致性 + fail-close 门禁（改规则必跑）
python3 pdf_to_md.py --auto <small_test_dir>  # 走一遍整条转换
```

---

## 7. 安全与合规要点

> 不是 web 服务项目，但有几个不容退让的边界，**任何修改都不能破坏**。

### 7.1–7.5 不可退让的边界

- **坚果云密码封禁护栏**：`MAX_PWD_ATTEMPTS = 3`，超限必须 `raise` 让用户介入（无限重试会触发 IP 封禁）。
- **不要直接运行 .exe**：`茶馆杂谈文件同步/` 里的 `.exe` 全部是 PDF 伪装。`rename_exe_to_pdf()` 之外**绝对不要**对这些文件做 `subprocess.run([...])`；碰到 `.exe` 一律先 `read(5) == b"%PDF-"` 判别。
- **状态标记用 ASCII**：旧版 Windows GBK 下 Unicode 符号会崩，一律 `[OK]`/`[FAIL]`/`[WARN]`，**不要回退到 Unicode**。
- **路径硬编码**：`/Users/allenwywang/...` 是单人项目本机化设计，**不要擅自抽参数**；确要改时至少同步更新 `sync.py`、`pdf_to_md.py`、`download.py`、`extract.py` 的同一常量。
- **Playwright → 本机 Chrome**：`channel="chrome"` 是已知选择（国内拉 chromium 太慢），改回默认写法前先确认网络可达。

### 7.6 AI 会话里跑脚本必须先清 PYTHONPATH

WorkBuddy / CodeBuddy 等宿主会通过 `PYTHONPATH` 注入 `sitecustomize.py`，patch `os.mkdir` / `Path.mkdir`：对**已存在**目录不遵守 `exist_ok=True`，伪报 `FileExistsError`（步骤 1 的 `mkdir assets` 必踩）。宿主默认 `python3` 常缺 `playwright`/`pdfplumber`/`fitz`。

AI 会话里统一用 `env -u PYTHONPATH /usr/bin/python3 sync.py`；本机 `/usr/bin/python3` 是 3.9.6 且依赖齐全，用户自己终端不需要这层包装。这是**执行环境差异，不是代码 bug**——不要改 `mkdir` 调用。

---

## 8. 常见调试指引

故障定位统一见 `.kimi-code/skills/chaguan-sync/references/troubleshooting.md`（含存量库标定基线，改阈值前必读）。

---

## 9. 修改时的红线

- **不要改动** file_id 正则 `r'^(\d{4}更新)[：:](.+)[：:]\s*(\/?i[a-zA-Z0-9/]{8,})(?:[：:\s]*密码[：:]([a-zA-Z0-9]+))?\s*$'` 的 file_id 字符类 `[a-zA-Z0-9/]`（`/` 兼容历史脏字符前缀；`i` 前缀与前置 `\/?`、`[：:\s]*密码` 是容错）。
- **不要把** `find_last_date_line` 的 `max(...) by line_no` 改成按出现位置（多列数据下会重复抓旧列）；**不要**把 `>= start_line` 改回 `>`（会漏掉"上次日期当天最右列"那条）。
- **不要删除** `renamed = rename_exe_to_pdf()`（`convert_batch()` 只 glob `*.pdf`）；**不要**绕过 `download_entries()` 的 `[SKIP]` 预检（§4.6）；**不要**移除 `channel="chrome"`（§7.5）。
- **不要**增删 `progress.json.history` entry 的字段名（下游人工复盘依赖稳定 schema）。
- **不要**绕过 `_file_matches_short_id()` 的前缀表 `{"JM": ["JM"], "WP": ["外篇","WP"], "python": ["python学习材料","ptyhon学习材料"]}`（WP 与 python 的真实下载文件名与条目名不一致；`ptyhon学习材料` 是 python904 的蓝奏云误拼变体）。
- **不要把** `archive_pdfs()` 改成覆盖同名 `.pdf`（存档只追加，覆盖破坏历史真相）、把 PDF 放进知识库 `MARKDOWN_DIR`（MD 里 `> 原文件：xxx.pdf` 只是溯源）、或往项目资料库写 `.md`（MD 只在 MARKDOWN_DIR 生成）；**不要把** `archive_pdfs()` 改回双目的地（知识库只放 `.md`、PDF 只进资料库；`(copied, skipped)` 是单目的地口径，2026-11-12 前的旧口径已废）；**不要改动** `classify_project_dest()` 分类规则：JM → `历史学习资料-<发布年>`（`<=2020` 进 `历史学习资料-2020及以前`），python/ptyhon/外篇/WP → `Python学习材料`；未识别前缀不擅自归类，只外部归档 + `[WARN]`。
- **不要**让 `backup_to_external.py` 覆盖备份侧内容不同的同名文件、删除备份侧额外文件、自动创建备份根目录、或挂 launchd/cron 定时任务——只列异常不覆盖、只报告不删除、未挂载必须 exit 2、手动执行；**不要改动** `DIR_MAP`。
- **不要**把 JM 文件名改回 `YYYY年MM月_JMxxx 标题`/`JMxxx 标题`（已统一为 `YY.MM月-JMxxx-标题`，`scripts/naming.py` 是唯一事实源）；**不要**让 python / 外篇 / WP 重新进知识库 `MARKDOWN_DIR`。
- **不要移除** `pdf_to_md.py::_convert_light` 里的 `md_layout.layout()` 调用、门禁判断或 `md_content == raw_md` 断言，也不要把 `do_format` 默认值改成 `False`（全库排版成果不回归的唯一防线；`--no-format` 只用于诊断）。
- **不要删掉** `zlsdcg_finalize_review.py` 的「同一 wordpress_id / 来源链接已在知识库 → 判重复」判定（否则增量重跑会重复发布已归档文章）；**不要在** `zlsdcg_verify.py` 里写死源站文章总数（读 `fetch_report.json` 的 `fetched_total`）；**不要**把 `zlsdcg_download_assets.py` 与 `zlsdcg_finalize_assets.py` 连着跑（前者改写暂存 MD 的图片引用，后者随后误判失败并阻断发布）；知识库扫描必须递归（§4.5）。
- **不要**让公众号管线的 `trim_promo_tail.py` / 渲染改动个人站管线的 MD——`公众号直采/` 是两条管线共用的目录（§2），公众号管线只处理 `source=mp.weixin.qq.com` 的文件。
- **不要**未经用户明确指定并二次确认就跑全量同步——三条通道默认只做增量（skill `doc-ingest`「执行铁律」）：个人站 `run_zlsdcg_sync.sh prepare|publish`（**公众号日常归档主通道**），微信只做 30 天周期的人工遗漏回扫（`fetch --since-days 35`；不带 `--since-days`/`--full` 直接拒绝），蓝奏云 `run_lanzou_sync.sh` 续跑；怀疑漏抓先跑对账定位缺口，别整站重来。
- **不要**让 `wechat_backscan_reminder.py` 自动抓包或改动系统状态（不得调 subprocess / hosts / 微信 / 证书）；**不要**把它的失败当同步失败（只 `[WARN]`，不得 `exit`）；**不要**把「状态损坏 / 时间在未来」判成未到期；**不要**日常设 `WECHAT_BACKSCAN_STATE_FILE`（只用于隔离验证）。

---

## 10. 版本/状态速览

- 主推入口 `scripts/sync.py`；Markdown 只用 `light`（双引擎），转换即排版（§4.5）；归档**单目的地**（§4.7）；外置盘备份手动（§4.8）。
- 历史补档部分 Markdown 仍有纯图片页 QC 警告，**原版 PDF 存档完整**——已知情况。编号完整性以 `audit_dates.py` 为准（10 处正文编号笔误是存量稳态）。
- **zlsdcg 个人站**：2026-12-30 增量轮（源站 2716、复核 693、新增入库 20），验收 0 问题；此后按 §5.8 只同步新增并有判重自检。**公众号日常归档主通道，非 100% 完整快照**。
- **微信回扫**：每 30 天提醒一次 35 天遗漏回扫（只读钩子，不阻断同步）；2026-12-30 轮已完成（35 天 70 篇、新增 60、对账未归类 0），细则见 skill「管线 B」。

---

## 11. 完整性验证

`sync.py` 步骤 9 的 `verify_completeness()` 在 last_date ~ latest_date 范围内逐条检查。

- **5 状态**：`ok`（PDF+MD）/ `needs_convert`（有 PDF 无 MD）/ `needs_unzip` / `needs_rename`（.exe 未改名）/ `missing`。
- **匹配**：短 ID（`JM1066`/`WP330`/`python873`）映射到产物真实前缀（见 §4.7）。
- **断号**：`_detect_sequence_gaps()` 查 JM / WP / python 三系列连续性。**每次同步都要查。**
- **增量口径**：只查 `last_date` 锚点（含边界日前序条目）到 `latest_date` 的新增编号是否连续，**不扫全库**。
- **报告落盘**：`data/completeness_report.json`（`by_status`/`missing`/`sequence_gaps`）。

**补跑历史遗漏**：打 `missing` → 补下 → 解压+改名+转 MD → 复跑确认 0 缺失。
