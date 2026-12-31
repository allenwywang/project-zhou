# PDF 图文对齐与排版门禁修复 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [x]`) syntax for tracking.

**状态：** 执行中（2026-12-31）。

**Goal:** 让排版规则（`md_layout` + 知识库侧 `format_chaguan_md.py`）两侧同步支持 YAML frontmatter，修掉 1172 个存量 JM MD 的「正文字符不守恒」门禁失败（`test_md_layout.py` 从 5 项失败到零失败）；补齐 L2 的 2 张遗漏图；把 kimi-pdf 插件实测结论沉淀成可复用文档。

**Architecture:** 在 `md_layout.py` 里新增一层「头部解析」——把文件拆成 `[frontmatter | body]` 两段，frontmatter 逐字保留、不参与正文排版与字符守恒；正文走既有 2026-11-12.1 规则一字不改。知识库侧 `format_chaguan_md.py` 做**镜像改动**，由 `test_md_layout.py` 的双份逐例比对保证不漂移。`verify()` 的 `src_chars`/`dst_chars` 只统计正文，frontmatter 字符不计入。

**Tech Stack:** Python 3.9.6（`/usr/bin/python3`）、PyMuPDF（`fitz`）、标准库 `unittest` 风格独立回归脚本（沿用项目既有 `test_md_layout.py` 形态，不引入 pytest）。

**Spec:** `docs/superpowers/specs/2026-12-31-pdf-graphics-alignment-design.md`

---

## Global Constraints

- 所有命令在项目根 `/Users/allenwywang/allen个人项目/project-zhou` 下执行；Python 一律用 `env -u PYTHONPATH /usr/bin/python3`（AGENTS.md §7.6：宿主注入的 `sitecustomize.py` 会伪报 `FileExistsError`）。
- **Git 仓库**：`main` 分支有未提交改动（上一轮工作的 5 个文件 + 本轮的 spec/plan）。**不执行 `git commit`**（用户未要求提交）；改动留在工作区，由严哥审阅后自行提交。
- **知识库 `历史学习资料/` 非 Git**：任何写入前**必须**备份到 `/tmp`，并在 SDD ledger 记录备份路径。
- **两侧同步铁律**：改 `md_layout.py` 必须同步改 `历史学习资料/历史学习/ops/scripts/format_chaguan_md.py`，并同时 bump 两侧 `RULE_VERSION`（AGENTS.md §4.5 / §9）。
- **TDD 铁律**：每个 Task 先写失败断言并亲眼看到 RED（因功能缺失而失败，非语法错误），再写最小实现转 GREEN。
- **禁止触碰**：`pdf_to_md.py` 的 `md_layout.layout()` 调用与门禁判断、`do_format` 默认值、`md_layout` 的正文排版规则（`rebuild_paragraphs` / `strict_blank`）、存量 1172 个 JM MD、存档库既有 PDF、`progress.json` schema。
- **子代理**：一律使用 `k3.2 flash`（`kimi-code/k3.2-flash`）。
- **状态标记**：ASCII（`[OK]`/`[FAIL]`/`[WARN]`），不用 Unicode 符号（AGENTS.md §7.3）。

## SDD Ledger

任务进度与裁定记录在 `.superpowers/sdd/2026-12-31-pdf-graphics-alignment/progress.md`。每个 Task 完成时追加：Task 号、状态、验证命令与结果摘要、遇到的裁定（若偏离 spec 则记录理由）。

---

## Review Focus（测试不易覆盖但最易伤用户的 5 类输入/边界）

1. **正文里出现 `---` 分隔线**（茶馆杂谈原文常见水平线）：frontmatter 解析若不区分「文件开头的 `---`」与「正文里的 `---`」，会把正文分隔线连同后面内容一起吞掉，**且因为 frontmatter 不参与守恒计算，这类吞字不会被门禁发现**——静默掉字，最危险。（由 Task 1 的 R5/R14 负例覆盖）
2. **frontmatter 未闭合**（只有开头 `---` 没有结束 `---`）：必须整体按无 frontmatter 处理，否则会把半个文件当元数据丢掉。（R1/R2/R14 覆盖）
3. **frontmatter 里的 `title` 与正文首行 H1 重复**：存量文件里 `title: "拐卖补遗"` 与正文 `# JM320 拐卖补遗` 同时存在，H1 生成规则若不做等价检测会输出两个 H1。（R9~R11 覆盖）
4. **存量 1172 个文件必须零改写**：规则改动的第一风险不是「新的转换出错」，而是「存量成果被重排」。必须用 sha1 全量比对证明。（AC2/AC3 覆盖）
5. **门禁不能被放宽**：字符守恒若为了「让 frontmatter 文件通过」而把 frontmatter 字符计入正文，或把比较范围改宽，整个门禁就失去意义。（Anti-goal A1；AC5 要求既有负例全部仍通过）

---

### Task 1: `md_layout` 两侧同步支持 YAML frontmatter

**Files:**
- Modify: `scripts/md_layout.py`
- Modify: `/Users/allenwywang/allen个人项目/历史学习资料/历史学习/ops/scripts/format_chaguan_md.py`
- Test: `scripts/test_md_layout.py`

**Interfaces:**
- `md_layout.py` 新增：`parse_frontmatter(text) -> tuple[str, str]`（返回 `(frontmatter, body)`，无 frontmatter 时返回 `("", text)`）；`format_markdown(text, name)` 内部改为先切分再排版；`verify(raw, formatted, name)` 的 `src_chars`/`dst_chars` 只统计正文。
- 知识库侧 `format_chaguan_md.py` 镜像提供 `parse_frontmatter(text)`，`format_text(text, name)` 与 `verify_text(raw_text, formatted_text, name)` 同步调整。

- [ ] **Step 1: 写失败断言（RED）**

  在 `scripts/test_md_layout.py` 新增「frontmatter 专项」段落：
  - 黄金样本 `GOLDEN_FM`：至少 3 条，含 (a) 完整 frontmatter + `>` 引用块正文、(b) frontmatter + 已有正文 H1（测 R11 去重）、(c) frontmatter 内含 `title` 字段但正文无 H1。断言：
    - `parse_frontmatter(t)` 返回的 frontmatter 与原文**逐字相等**（含两端 `---` 与换行）
    - `format_markdown(t, name)` 对已带 frontmatter 的输入 **幂等**（`== t`）
    - `layout(t, name)["ok"] is True`
    - frontmatter 字符**未**计入 `src_chars`（断言 `src_chars` 等于只对 body 计算的值）
  - 负例 `NEG_FM`：至少 2 条，含 (a) 只有开头 `---` 没有结束 `---`（R1/R2）、(b) 正文中间有独立 `---` 分隔线且其后正文必须完整保留（R5/R14）。断言：不得把正文分隔线吞掉、门禁仍通过。
  - 修改存量幂等判定为 spec R12 三项：`format_markdown(t) == t` **且** `layout(t)["ok"] is True` **且** 两侧输出一致。

  同时新建一个只读巡检脚本 `scripts/check_stock_layout.py`（不入正式测试目录，属运维脚本）：遍历知识库 JM 系列全部 MD，逐个跑 `layout()`，输出通过/失败统计与失败文件清单，**只读不写**。

- [ ] **Step 2: 运行确认 RED**

  - Run: `cd scripts && env -u PYTHONPATH /usr/bin/python3 test_md_layout.py`
  - Expected: FAIL，frontmatter 专项断言失败（当前 `parse_frontmatter` 不存在 → `AttributeError`；或 frontmatter 样本 `format_markdown` 不幂等）。
  - Run: `cd scripts && env -u PYTHONPATH /usr/bin/python3 check_stock_layout.py`
  - Expected: 输出「通过 0 / 失败 1172」，失败清单含已知样本。

- [ ] **Step 3: 实施 `scripts/md_layout.py` 改动**

  实现 `parse_frontmatter(text)`：
  - 用 `text.splitlines(keepends=True)` 保留原始换行；
  - 第一行 `strip()` 后必须是 `---`（R1），否则返回 `("", text)`；
  - 从第二行起找**独立成行**且 `strip() == "---"` 的行（R2），命中则 frontmatter = 这些行的原文（含两端），body = 其余；
  - body 开头跳过空行（R4）；
  - 未命中结束符则返回 `("", text)`（未闭合不吞）。

  调整 `format_markdown`：
  - 先 `fm, body = parse_frontmatter(text)`；
  - 对 `body` 走既有 `parse` → `rebuild` → `render`；
  - H1 生成：若 frontmatter 有 `title:` 字段且非空（R9），用它作标题；再检测 body 首行是否已是等价 H1（`# <title>` 或 `# JM<num> <title>`），等价则不插入（R11）；
  - 输出 = frontmatter 原文 + 空行 + 渲染结果（frontmatter 逐字保留，R3/R7）。

  调整 `verify`：
  - `src_chars` / `dst_chars` 只对**正文**计算（R6）——把 frontmatter 从两边都剥离后再统计；
  - `heading_ok` 判定针对最终输出的首个 H1；
  - 其余门禁项语义不变。

  `RULE_VERSION` bump 到 `"2026-12-31.1"`（R15）。

- [ ] **Step 4: 镜像改动知识库侧 `format_chaguan_md.py`**

  同一路径 `/Users/allenwywang/allen个人项目/历史学习资料/历史学习/ops/scripts/format_chaguan_md.py` 做等价实现。要求：**函数名可不同但行为必须逐字等价**（`test_md_layout.py` 通过 `importlib` 加载两侧实现做比对）。
  - 该文件既有 `parse_original(text, name)` 负责头部解析，需在其之前插入 frontmatter 切分；
  - `format_text` 与 `verify_text` 同步调整；
  - `RULE_VERSION` bump 到 `"2026-12-31.1"`。

- [ ] **Step 5: 运行确认 GREEN**

  - Run: `cd scripts && env -u PYTHONPATH /usr/bin/python3 test_md_layout.py`
  - Expected: `[OK] 全部通过`（零失败）。
  - Run: `cd scripts && env -u PYTHONPATH /usr/bin/python3 check_stock_layout.py`
  - Expected: 「通过 1172 / 失败 0」。

- [ ] **Step 6: 存量零改写验证（AC3）**

  - 实施**前**（本 Task Step 1 之前就应采集）与实施**后**各跑一次 sha1 清单：
    ```bash
    find "$KB/JM系列" -name "*.md" -exec shasum -a 1 {} \; | sort > /tmp/jm_sha_before.txt
    # ...实施...
    find "$KB/JM系列" -name "*.md" -exec shasum -a 1 {} \; | sort > /tmp/jm_sha_after.txt
    diff /tmp/jm_sha_before.txt /tmp/jm_sha_after.txt   # 必须无差异
    ```
  - Expected: `diff` 无输出。若有差异，立即 `git checkout scripts/md_layout.py` 并排查。

- [ ] **Step 7: 更新 SDD ledger**

  追加 Task 1 记录：验证命令、RED/GREEN 结果、存量 sha1 比对结论、任何裁定。

---

### Task 2: AGENTS.md 同步（规则层与红线层）

**Files:**
- Modify: `AGENTS.md`（§4.5 排版章节、§6 质检章节、§9 红线章节、§2 目录清单）

- [ ] **Step 1: 更新 §4.5**

  写明 frontmatter 排版规则（spec §3.1 的 R1~R11 摘要），注明「头部两种格式：YAML frontmatter（存量实际格式）与 `>` 引用块（转换器输出格式），两者都受支持」。

- [ ] **Step 2: 更新 §6**

  测试口径改为三项（幂等 + 门禁通过 + 两侧一致）；补 `check_stock_layout.py` 的用途（存量只读巡检）。

- [ ] **Step 3: 更新 §9 红线**

  加三条：
  - 「不要单侧修改排版规则」
  - 「不要把 frontmatter 字符计入正文字符守恒」
  - 「不要在 frontmatter 解析里吞掉正文里的 `---` 分隔线」

- [ ] **Step 4: 更新 §2 目录清单**

  补 `pdf_aligned_md.py` / `backfill_md_images.py` / `check_stock_layout.py` 三项（`pdf_assets.py` / `render_verify.py` 上一轮已补）。

- [ ] **Step 5: 验证**

  人工评审四条是否与实现一致；确认 AGENTS.md 无与 spec 矛盾的表述。

---

### Task 3: 补齐 L2 的 2 张遗漏图

**Files:**
- Modify: `scripts/backfill_md_images.py`（支持"源 PDF 无同名 MD"场景：合订卷与外篇）
- Create/Modify: 知识库对应 MD 与 `_assets/`（**先备份**）

- [ ] **Step 1: 备份知识库目标文件**

  ```bash
  B=/tmp/kb_backup_20261231_task3
  mkdir -p "$B"
  cp <目标 MD> "$B/"
  ```
  在 SDD ledger 记录备份路径。

- [ ] **Step 2: 确认两篇的归属与承载方式**

  - `孤苑白首二十年外篇（4）.pdf`（1 张图）→ 知识库对应 MD 为 `系列/孤苑白首二十年/2019/2019-08-24_外篇4.md`（此前 MD 引用数为 0，但 PDF 有 1 张图 → 需回填）
  - `Python学习材料22-32.pdf`（1 张图，合订卷）→ **无单篇 MD**。需确认该图属于合订卷里哪一篇，或判定为「合订卷整体资产、无对应 MD 载体」并**明确不补**（避免造出错误归属）。

  产出书面裁定并记入 ledger。

- [ ] **Step 3: 实施回填**

  对判定为「有对应 MD」的篇目跑 `backfill_md_images.py`；对判定为「无对应 MD」的篇目，按裁定结论处理（不补，并在 spec/ledger 记录理由）。

- [ ] **Step 4: 验证（AC8）**

  逐篇核对：PDF 图数 == MD 引用数 == 落盘合法 PNG 数；正文文字未被改写。

---

### Task 4: 沉淀 kimi-pdf 插件能力文档

**Files:**
- Create: `references/pdf-capabilities.md`

- [ ] **Step 1: 写文档**

  内容至少覆盖：
  - **插件定位**：纯 skill 插件无 MCP，5 条创建路线 + 5 类处理能力，`inspect` 强制视觉验收
  - **依赖与本机现状**：已装齐的 Python 库与 Playwright（含 `npm root -g` 探测机制与系统 Chrome 回退）、未装的 tectonic
  - **三条创建路线实测结论**：HTML（质量最高，公式编号 `float:right` 错位缺陷）、md2pdf（xhtml2pdf **行宽溢出裁剪**，行 bbox 597pt > 页宽 595.28pt）、ReportLab（`Title` 样式中文黑方块，须全局覆盖字体）
  - **与 project-zhou 的分工**：插件提供广度（浏览器排版/公式/图表/Mermaid/LaTeX/表单），project-zhou 提供护栏深度（双引擎质检/四重门禁/双份回归/原件保护/图文对齐）
  - **可直接复用的做法**：Chrome 路线（`zlsdcg_render_pdfs.py`）的渲染配方、KaTeX/Mermaid 引入方式、CJK 字体策略
  - **不要照搬的**：插件 `cmd_extract.py` 的图片裸流提取（不保证合法 PNG），改用 PyMuPDF `fitz.Pixmap` 完整解码

- [ ] **Step 2: 人工评审**

  确认结论都有实测依据（引用的具体现象、行号、数值来自本轮真实运行），无编造。

---

### Task 5: 项目标准验证与收尾

**Files:** 无新增（只跑验证）

- [ ] **Step 1: 项目最低验证**

  ```bash
  cd scripts
  env -u PYTHONPATH /usr/bin/python3 -c "import extract, parse_html, fetch_jianguoyun, download, pdf_to_md, archive_pdfs, naming, audit_dates, sync, md_layout, series_to_md, zlsdcg_render_pdfs, pdf_assets, pdf_aligned_md, backfill_md_images, render_verify, check_stock_layout"
  env -u PYTHONPATH /usr/bin/python3 test_md_layout.py
  ```

- [ ] **Step 2: zlsdcg 渲染自测**

  ```bash
  env -u PYTHONPATH /usr/bin/python3 scripts/zlsdcg_render_pdfs.py --self-test
  ```
  Expected: `[OK] 自测通过`。

- [ ] **Step 3: PDF→MD 端到端回归（不写知识库）**

  用一个含图 JM PDF 跑 `pdf_to_md.py --extract-images` 到临时目录，确认排版门禁通过 + 图文对齐生效 + 图片引用合法。

- [ ] **Step 4: 存档库与知识库零改动确认**

  确认除 Task 3 明确记录的改动外，存档库 `周老师茶馆历史文档/` 与知识库其余文件 mtime/sha1 未变。

- [ ] **Step 5: 清理临时产物**

  删除 `/tmp/kimi-pdf-test/` 下本轮临时 PDF/图片（保留知识库备份直到严哥确认）。

- [ ] **Step 6: 更新 SDD ledger 并汇报**

  汇总各 Task 验证结果、遗留项、偏离 spec 的裁定。
