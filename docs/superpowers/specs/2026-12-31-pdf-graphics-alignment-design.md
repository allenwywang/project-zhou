# PDF 图文对齐与排版门禁修复 · 设计规格说明（Spec）

- **日期**：2026-12-31
- **状态**：待严哥审阅。用户指令为「梳理遗漏事项处理计划并采用 sdd 驱动实施」，故 spec/plan 完成后直接进入执行，裁定记录写入 `.superpowers/sdd/2026-12-31-pdf-graphics-alignment/progress.md`。
- **适用代码库**：`/Users/allenwywang/allen个人项目/project-zhou/`（Git 仓库，`main` 分支）。知识库 `历史学习资料/` 为**非 Git 目录**，涉及知识库写入需单独备份。
- **前置背景**：同日已完成 kimi-pdf 插件依赖安装、三条创建路线实测、插件能力对比、存档库 5499 个 PDF 全量盘点、图文对齐能力补齐（`pdf_aligned_md.py` / `pdf_assets.py` / `backfill_md_images.py` / `render_verify.py`）。

---

## 1. Intent 与 Why（目标与背景）

上一轮工作结束时遗留 4 项未处理事项。经本轮调研，其中 **1 项的严重性此前被低估**：

### 1.1 遗漏项清单（调研后的事实）

| # | 事项 | 调研结论 | 严重性 |
|---|---|---|---|
| **L1** | `test_md_layout.py` 5 项「存量幂等」失败 | **不是 5 个文件的问题，是 1172 个文件的问题**。`md_layout.layout()`（= `format_markdown` + `verify`）对**全部** JM MD 判「正文字符不守恒」。根因：两侧排版实现**都不认识 YAML frontmatter**，把 frontmatter 行当普通正文处理 | **P0** |
| **L2** | Python/C++ 学习材料 2 张图未进 MD | `孤苑白首二十年外篇（4）.pdf`（外篇，命名不匹配）与 `Python学习材料22-32.pdf`（合订卷，无单篇 MD）。源图确实存在，只是无对应 MD 载体 | P2 |
| **L3** | JM4 的图 7/8/10/11/12 落在文首 | 这些图在 PDF 里位于**纯图页**（无锚点文本），无法定位到具体段落。属设计上的**可接受降级**，非缺陷 | P3（仅需文档化） |
| **L4** | kimi-pdf 插件能力未沉淀 | 插件的实测结论（3 条路线各自的缺陷、CJK 字体策略、xhtml2pdf 溢出裁剪）只存在于对话中，下次无法复用 | P2 |

### 1.2 L1 为什么是 P0

`pdf_to_md.py::_convert_light` 调用的是 `md_layout.layout()`，而该函数对 frontmatter 文件**必然抛 `[LAYOUT-FAIL]`**：

```
raise RuntimeError("[LAYOUT-FAIL] %s: %s" % (md_filename, "; ".join(layout["reasons"])))
```

即：**任何 frontmatter 格式的 JM PDF 走 PDF→MD 转换都会被 fail-close 门禁拒绝，一个字都不落盘。**

同时，`layout()` 对 frontmatter 文件的输出本身是**错的**（不只是门禁误判）：

```
输入:  ---\ntitle: "拐卖补遗"\nauthor: "周老师"\n...\n---\n\n# JM320 拐卖补遗\n\n后花园3号那篇文章...
输出:  # JM320 拐卖补遗\n\ntitle: "拐卖补遗"\n\nauthor: "周老师"\n\njm_number: 320date: "2022-02-09"\n\n...\n---\n\n# JM320 拐卖补遗\n\n后花园3号那篇文章...
```

三个具体缺陷：
1. **frontmatter 被拆成散段落**：`---` 分隔符与原始换行结构丢失，`jm_number: 320date: "2022-02-09"` 粘连成一行；
2. **H1 重复**：frontmatter 里的 `title` 被当作正文首行，又生成一个 `# JM320 拐卖补遗`；
3. **字符不守恒**：`src=1448 dst=1438`，差 10 个字符（丢失的正是 frontmatter 的分隔符与换行）。

**历史成因**：`backfill_frontmatter.py` 在同步链**后置**补齐 frontmatter（2026-11-12 起），但 `md_layout` 的规则（2026-11-12.1）是在**同一时期**设计并锁定的，两者的头部格式约定从未对齐——排版规则假定头部是 `> 来源：…` 引用块，而实际落盘的头部是 YAML frontmatter。

**实际影响范围**：知识库 1172 个 JM MD **全部**是 frontmatter 格式。若现在新增 JM 文章走同步链，`pdf_to_md.py` 会在 `layout()` 处直接抛异常，同步中断。

---

## 2. Goals / Non-goals / Anti-goals

### Goals（目标）

- **G1**：`md_layout` 与知识库侧 `format_chaguan_md.py` **两侧同步**支持 YAML frontmatter：完整保留 frontmatter 原文（字段、顺序、分隔符、换行），正文排版规则不变，门禁语义不变（frontmatter **不参与**字符守恒计算——它是元数据不是正文）。
- **G2**：`test_md_layout.py` **全绿**（54 项零失败），且测试口径修正为与生产口径一致（同时校验 `format_markdown` 幂等 **和** `layout()` 门禁结论）。
- **G3**：存量 1172 个 JM MD **不被改写**（frontmatter 补齐后已符合新规则，幂等成立）。
- **G4**：L2 的 2 张遗漏图补入知识库，方式与既有通道一致（`_assets/` + 正文引用）。
- **G5**：把 kimi-pdf 插件的实测结论沉淀成 `references/` 下的可复用文档（本项目 `references/` 不存在，按最小充分原则只写 1 篇，不新建目录体系）。
- **G6**：全流程零外部副作用——不改 `progress.json` schema、不动存档库既有 PDF、不触碰坚果云与微信管线。

### Non-goals（非目标）

- 不改动 `md_layout` 的**正文排版规则**（行尾终止标点断段、无终止标点拼接、strict_blank 空行语义）——本次只扩展**头部解析**，正文规则一字不动。
- 不把 frontmatter 改成 `>` 引用块格式（存量 1172 个文件已经是 frontmatter，改格式是更大规模的破坏性变更）。
- 不重跑 `backfill_frontmatter.py`（存量已全部补齐，见 L1 调研：1172/1172 都有 frontmatter）。
- 不做全量反刷（上一轮已论证不必要：MD 已完整承载 PDF 全部图文信息）。
- 不引入 pytest/unittest 目录（项目红线：无测试目录，`test_md_layout.py` 是独立回归脚本）。
- 不为插件创建 MCP server 或改造插件本体（插件是 Moonshot 官方件，只读使用）。

### Anti-goals（反目标，出现即视为验收失败）

- **A1**：为了让测试变绿而放宽门禁——比如把 `verify()` 的字符守恒计算改成忽略更多字符、或把 frontmatter 字符计入正文后再比较。门禁是「全库排版成果不回归的唯一防线」（AGENTS.md §9 红线），只能让规则更准，不能让检查更松。
- **A2**：只改一侧（只改 `md_layout` 或只改 `format_chaguan_md.py`）——AGENTS.md §4.5 明令「改规则两侧同步 + bump 版本号」，`test_md_layout.py` 的双份一致性比对正是为此存在。
- **A3**：在 `md_layout` 里新增 frontmatter 解析但**不让 `verify()` 跳过 frontmatter**——若 frontmatter 参与字符守恒，任何 frontmatter 文件都必然失败，等于没修。
- **A4**：改写存量 1172 个 MD 文件（哪怕只是"统一格式"）——它们是存量资产，无 Git 保护，改写不可逆。
- **A5**：把 `test_md_layout.py` 的存量幂等样本从 5 个删掉以让测试通过——那是掩盖问题，不是解决问题。
- **A6**：frontmatter 解析用「遇到 `---` 就跳到下一个 `---`」这种简单实现而不处理 `---` 出现在正文中的情况（正文里的水平线会被误吞）。

---

## 3. 口径与精确规则（Domain Rules）

### 3.1 frontmatter 识别规则（唯一事实源，两侧必须一致）

| 规则 | 定义 |
|---|---|
| **R1 起始条件** | 文件**第一行**必须是 `---`（允许行尾空白），且其后存在第二个独立成行的 `---` 才算 frontmatter。否则整个文件按无 frontmatter 处理。 |
| **R2 结束条件** | 第二个 `---` 必须是**独立成行**（前后只有空白）。`---` 内嵌在正文行中间不算。 |
| **R3 提取范围** | frontmatter = 第一行 `---` 到结束 `---` 行**含两端分隔符**，作为**不参与正文处理**的整体保留。 |
| **R4 位置** | frontmatter 之后允许 0~N 个空行；正文从 frontmatter 后第一个非空行开始。 |
| **R5 后续分隔线** | frontmatter **之后**正文里出现的独立 `---` 行，仍按既有规则处理（正文分隔线），**不被吞进 frontmatter**。 |
| **R6 字符守恒** | frontmatter 字符**不计入**正文守恒计算。守恒只针对正文部分（`src_chars` / `dst_chars` 均只统计正文）。 |
| **R7 幂等** | 对已带 frontmatter 的文件，`format_markdown()` 必须原样返回（frontmatter 逐字保留，正文幂等）。 |
| **R8 无 frontmatter 兼容** | 无 frontmatter 的文件行为与 2026-11-12.1 规则**完全一致**（含 `> 来源：…` 引用块头部、H1 生成、meta 渲染）。 |

### 3.2 frontmatter 内 H1 冲突消解

存量 frontmatter 含 `title: "拐卖补遗"` 字段，规则需决定是否据此生成 H1：

- **R9**：frontmatter 存在时，**H1 由 frontmatter 的 `title` 字段生成**（若该字段存在且非空），格式为 `# <title>`；`title` 缺失时回退用文件名推导（与 `title_from_filename` 现有行为一致）。
- **R10**：生成的 H1 插在 frontmatter **之后**、正文之前。frontmatter 原文本身**不被改写**（不删除 `title:` 字段）。
- **R11**：正文中若已存在 H1（与生成的重复），**正文里的那个保留、生成的那个不重复插入**——即检测正文首行是否已是等价 H1（`# <title>` 或 `# JM<num> <title>`），等价则不插入，避免 R1.2 观察到的「H1 重复」。

### 3.3 测试口径（R2 相关）

- **R12**：`test_md_layout.py` 的「存量幂等」判定从 `format_markdown(t) == t` **扩展为**：
  1. `format_markdown(t) == t`（幂等）
  2. `layout(t)` 的 `ok == True`（门禁通过）
  3. 两侧实现对同一输入给出**相同**的格式化输出与相同的门禁结论。
- **R13**：测试样本**不删任何现有项**，只允许**新增**样本（如 frontmatter 专项黄金样本）。
- **R14**：新增 frontmatter 专项负例：frontmatter 未闭合（R1/R2 破坏）时**不得**被当作 frontmatter 吞掉。

### 3.4 版本与红线

- **R15**：`RULE_VERSION` 从 `2026-11-12.1` bump 到 `2026-12-31.1`，**两侧同步**。
- **R16**：本 spec 涉及的红线（AGENTS.md §9）在实施后需补充：
  - 「不要单侧修改排版规则」
  - 「不要把 frontmatter 计入正文字符守恒」
  - 「不要在 frontmatter 解析里吞掉正文里的 `---` 分隔线」

---

## 4. 变更边界（Files）

### 4.1 允许修改

| 文件 | 改动 |
|---|---|
| `scripts/md_layout.py` | 新增 frontmatter 解析；`verify()` 的守恒计算排除 frontmatter；`RULE_VERSION` bump；H1 生成逻辑按 R9~R11 调整 |
| `~/allen个人项目/历史学习资料/历史学习/ops/scripts/format_chaguan_md.py` | **同上一行的镜像改动**（两侧必须逐行等价，`test_md_layout.py` 会逐例比对） |
| `scripts/test_md_layout.py` | 存量幂等判定扩展为 R12 三项；新增 frontmatter 黄金样本与负例（R13/R14） |
| `scripts/backfill_md_images.py` | 支持合订卷/外篇这类**无同名 MD** 的图补入（Task 3） |
| `AGENTS.md` | §4.5 补 frontmatter 排版规则、§6 补测试口径、§9 补红线 |
| `references/pdf-capabilities.md` | 新建（Task 4）：kimi-pdf 插件能力与实测结论沉淀 |

### 4.2 允许新建

- `docs/superpowers/specs/2026-12-31-pdf-graphics-alignment-design.md`（本文件）
- `docs/superpowers/plans/2026-12-31-pdf-graphics-alignment.md`
- `.superpowers/sdd/2026-12-31-pdf-graphics-alignment/progress.md`（SDD ledger）
- `references/`（目录，含 `pdf-capabilities.md`）

### 4.3 禁止触碰

- `scripts/pdf_to_md.py` 的 `md_layout.layout()` 调用与门禁判断（AGENTS.md §9 红线）
- `scripts/pdf_to_md.py` 的 `do_format` 默认值（必须保持 `True`）
- `scripts/md_layout.py` 的**正文排版规则**（`rebuild_paragraphs` / `strict_blank` 语义）
- 存量 1172 个 JM MD 文件（**只读校验，不得改写**）
- 存档库 `周老师茶馆历史文档/` 下任何既有 PDF
- `progress.json` 的字段结构
- 坚果云 / 微信管线（`fetch_jianguoyun` / `doc-ingest` / `wechat_backscan_reminder`）

---

## 5. 验收标准（Acceptance Criteria）

| # | 标准 | 验证方式 |
|---|---|---|
| AC1 | `test_md_layout.py` 输出 `[OK] 全部通过`，零失败 | 直接跑脚本 |
| AC2 | 存量 1172 个 JM MD 逐个 `layout()` 均 `ok == True`，且 `format_markdown(t) == t` | 专项脚本遍历，**只读** |
| AC3 | 存量 1172 个文件 mtime 与 sha1 **完全未变** | 实施前后各取一次 sha1 清单比对 |
| AC4 | 两侧实现对同一 frontmatter 输入产出**逐字相同**的输出与相同门禁结论 | `test_md_layout.py` 的双份一致性比对 |
| AC5 | 无 frontmatter 的历史文件行为零变化（回归对照） | 现有 6 个黄金样本 + 现有负例全部仍通过 |
| AC6 | frontmatter 原文逐字保留（字段、顺序、分隔符、换行），不粘连、不丢行 | 黄金样本断言 |
| AC7 | 正文里的独立 `---` 分隔线不被 frontmatter 解析吞掉 | 新增负例（R14） |
| AC8 | L2 的 2 张图进入知识库，PDF↔MD 图数一致 | 逐篇核对图数与引用数 |
| AC9 | `references/pdf-capabilities.md` 含插件三条创建路线的实测结论与已知缺陷 | 人工评审 |
| AC10 | AGENTS.md 三处同步更新（§4.5 / §6 / §9） | 人工评审 |
| AC11 | 项目标准验证命令全部通过（模块导入 + 排版回归 + zlsdcg 自测） | 见 plan Task 5 |

---

## 6. 风险与回滚

| 风险 | 等级 | 缓解 |
|---|---|---|
| 改 `md_layout` 影响全库 1172 个 MD 的重排结果 | 高 | 两侧同步 + 双份一致性测试；实施前后 sha1 全量比对（AC3）；`RULE_VERSION` bump 便于回溯 |
| frontmatter 解析误吞正文 `---` | 中 | R5 明确 + R14 负例 |
| H1 生成规则变化导致既有 H1 重复 | 中 | R11 等价检测 + 黄金样本断言 |
| 知识库写入（Task 3）不可逆 | 中 | 知识库非 Git → 实施前**必须**备份到 `/tmp`，并在 ledger 记录备份路径 |
| 排版门禁被误放宽 | 高 | Anti-goal A1；AC5 要求既有负例全部仍通过 |

**回滚路径**：全部改动集中在 3 个 Python 文件 + 1 文档，`git checkout` 即可回到 `main`；知识库 Task 3 的 2 个 MD 与 `_assets/` 从备份恢复。
