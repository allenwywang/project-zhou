# PDF 能力与管线分工（kimi-pdf 插件实测）

> **实测日期**：2026-12-31 · **被测版本**：Kimi Code `kimi-pdf` **v0.2.21**
> **插件根目录**：`/Users/allenwywang/.kimi-code/plugins/managed/kimi-pdf/`
> **skill 根目录**（下文 `{skill}`）：`/Users/allenwywang/.kimi-code/plugins/managed/kimi-pdf/skills/kimi-pdf`
> 状态标记：`[OK]` 实测通过 / `[FAIL]` 实测出现缺陷 / `[WARN]` 需注意的限制。项目脚本均相对 `project-zhou/`。

## 1. 插件定位

纯 **skill 插件，无 MCP server**：`kimi.plugin.json` 只有 `skills: "./skills/"` 与 `skillInstructions`，无 `mcpServers` 字段，按需加载 skill。统一入口 `python3 {skill}/scripts/pdf.py <子命令>`（也可直接调 `cmd_*.py`）。

| 创建/处理路线 | 触发条件（`SKILL.md` 路由表） | 技术栈与依赖 |
|---|---|---|
| HTML（首选） | 有 Node.js + Playwright + 浏览器栈时的 PDF 创建 | Playwright + Paged.js（本地 `paged.polyfill.js` **v0.4.3**） |
| ReportLab（回退） | 无浏览器栈、简单或一次性 PDF | `reportlab` + `matplotlib` |
| LaTeX | 用户明确要 LaTeX / `.tex` / Tectonic | `tectonic` 单二进制（本机未装，本轮未实测此路线） |
| md2pdf（门禁极窄） | 仅限 swarm 子代理拼装的 `*.agent.final.md` 或 `*_sec{NN}.md` 且带标准 `[^id]` 脚注 | `markdown2` → `xhtml2pdf`（底层 ReportLab） |
| Process | 已有 PDF 的提取、页面操作、表单、Office→PDF | `pikepdf`、`pdfplumber`、PyMuPDF 等；Office→PDF 需 LibreOffice |

普通 Markdown 转 PDF **不走 md2pdf**，走 HTML（或回退 ReportLab）。Process 覆盖 5 类处理：文本/表格/图片提取、页面合并拆分旋转裁剪（`cmd_pages.py`）、AcroForm 表单填写（`cmd_form.py`）、元数据读写（`cmd_meta.py`）、Office→PDF（`cmd_convert.py`）。

**强制验收**：交付或改版式后必须跑 `python3 {skill}/scripts/pdf.py inspect <pdf绝对路径> -o <输出目录>`。它用 `pypdfium2` 逐页渲染、`Pillow` 算墨水率（`cmd_inspect.py` 默认 `min_ink_ratio=0.003`，低于 0.3% 报 `low_content_page`）并生成 `contact-sheet.png`。[WARN] 它**只查像素墨水/稀疏页**，查不出文本行超宽裁剪，也查不出「文本层在但视觉断句」或字符丢失，不能替代本项目的 `render_verify.py`。

## 2. 本机依赖现状（2026-12-31 实测）

Python 为系统 `/usr/bin/python3`（3.9.6），包落在 `~/Library/Python/3.9/lib/python/site-packages`：

| 来源 | 包与实测版本 |
|---|---|
| 本轮 `pip3 install --user` 新装 | `reportlab 4.5.1`、`markdown2 2.5.5`、`xhtml2pdf 0.2.17`、`pikepdf 9.11.0` |
| 本机原有（实测版本） | `pdfplumber 0.11.8`、`PyMuPDF(fitz) 1.26.5`、`pypdfium2 5.6.0`、`Pillow 11.3.0`、`matplotlib 3.9.4`、Python `playwright 1.60.0` |

- **Node Playwright 探测坑（`[FAIL]` → 已解）**：Playwright 用 `npm i -g` 装在全局（`/Users/allenwywang/.nvm/versions/node/v24.22.1/lib/node_modules/playwright`，实测 `1.66.1`）。从任意 cwd 直接 `node -e "require('playwright')"` **会失败**（Node 不解析全局 `node_modules`）。插件 `{skill}/scripts/browser_helper.js` 的 `loadPlaywright()` 先试直接 `require`，失败再读 `PLAYWRIGHT_PATH`/`NODE_PATH` 并执行 `npm root -g`，用 `Module.createRequire(<npmRoot>/playwright/package.json)` 加载。**自写 Node 脚本要么复用该 helper，要么用 Python `playwright`**（项目管线用后者）。
- **Chromium 不用额外下载**：`browser_helper.js` 检测期望 chromium 不存在时回退到已装浏览器，`diagnostic` 输出 `status: fallback`，指向系统 Chrome `/Applications/Google Chrome.app/Contents/MacOS/Google Chrome`。
- **外部命令**：`tectonic` **未装**（`which tectonic` 无结果）；`soffice`（`/opt/homebrew/bin/soffice`）、`fc-list`（`/opt/homebrew/bin/fc-list`）、`tesseract`（`/opt/homebrew/bin/tesseract`）均已装。
- **CJK 环境变量**：`DAIMON_CJK_FONT_REGULAR` / `DAIMON_CJK_FONT_BOLD` 是 Daimon 运行环境专有，本机 shell **未设置**。ReportLab 路线按 `routes/reportlab.md` 原样跑会因拿不到变量报错，须改用系统 TTF（实测 `/System/Library/AssetsV2/com_apple_MobileAsset_Font8/53fe5be564086fefc7523ccd0a31200acf92e0e5.asset/AssetData/STHEITI.ttf` 可用）。md2pdf 自己探测到 `/Library/Fonts/Arial Unicode.ttf`。

## 3. 三条创建路线的实测结论

### HTML 路线（Playwright + Paged.js v0.4.3）——首选
- `[OK]` 中文正文/标题、三线表、matplotlib 图表、Mermaid 图、代码块、引用均渲染正确、版式完整。
- `[FAIL]` **公式编号错位**：`routes/html.md` 示例 `.equation::after { content: attr(data-label); float: right; }` 在 Paged.js 分页 DOM 重排下失效——实测 `(1)` 跑到第二个公式右侧、`(2)` 独自落在下方一行。文字建议写的是 flex + `data-*`，示例却用了 `float: right`，应避开 `float`（写法见 §5.2）。
- `[WARN]` **CSS Counter 告警**：Paged.js 重排 DOM 会破坏 `counter-reset` / `counter-increment` / `counter(...)`，转换脚本会告警。图/表/公式编号一律用 `data-label` 或显式 HTML 文本；目录页码用 `target-counter()` 可以，但不要用 `leader()`（本地 polyfill 未实现，整条 `content` 会被丢弃）。**不要手动引入 Paged.js**，`html_to_pdf.js` 会自动注入本地 polyfill，重复引入会导致页数翻倍与版式损坏。

### md2pdf 路线（markdown2 → xhtml2pdf）
- `[OK]` 脚注引用、超链接、表格、参考文献渲染正确；中文字体自动命中 `Arial Unicode.ttf`。
- `[FAIL]` **行宽溢出静默裁剪**：实测文本行右边界 **597pt / 596pt**，超出 A4 页宽 **595.28pt**，视觉上句子被硬截断（如 `"就是在写盘之"` 后断掉）。但**文本层仍可提取、页数正确、inspect 与结构检查全过**。只有用 PyMuPDF 拿行 bbox 比对页边界（`render_verify.py`）才能发现。
- 背景：`xhtml2pdf` 没有浏览器级真回流；且 `md2pdf` 的设计门禁只面向 swarm 带标准脚注的产物，普通文档不该用它当通用 MD 转换器。

### ReportLab 路线
- `[OK]` 正文、表格、插图质量好，字符守恒校验通过。
- `[FAIL]` **标题黑方块**：内置 `styles['Title']` 默认 `fontName='Helvetica'`，即使正文样式换了 CJK 字体，中文标题仍渲染成黑方块（代码块裸 `Courier` 同理，见 `routes/reportlab.md` 对 monospace CJK 的提示）。**必须遍历覆盖所有用到的 ParagraphStyle（含 `Title`/heading/code）的 `fontName` 与 `fontName` 对应 bold 映射**。

### 处理能力的两个边界（不要照搬）
- **无 OCR**：插件脚本与文档均未内置 OCR。需要 OCR 时与本机 `tesseract` 外部组合（先渲染/导出页面图像再调 tesseract），不要把插件 Process 当成自带 OCR 工具。
- **图片提取写法有坑**：`{skill}/scripts/cmd_extract.py` 的 `extract_image()` 对 `/XObject` 调 `obj.read_raw_bytes()` 直接写文件——`read_raw_bytes()` 返回未解码的原始流，`/FlateDecode` 解码出的像素数据**未必是合法 PNG**。本项目 `scripts/pdf_assets.py` 用 PyMuPDF `fitz.Pixmap(doc, xref)` 完整解码（并处理 CMYK/alpha 转 sRGB），**不要照搬插件写法**。

## 4. 与 project-zhou PDF 管线的分工

| 环节 | 脚本（`scripts/`） | 用了插件什么 | 本项目自有的（插件没有的） |
|---|---|---|---|
| 下载/归档 | `sync.py` / `archive_pdfs.py` | — | `.exe` 头 `%PDF-` 伪装判别、坚果云密码最多 3 次封禁护栏、单目的地存档且不覆盖 |
| PDF→MD 文本 | `pdf_to_md.py` | pdfplumber 文本层提取（同源库能力） | 双引擎交叉质检（pdfplumber+PyMuPDF 逐页比字符，差比 `>0.15` 报警、单侧为 0 判漏提取） |
| 转换即排版 | `md_layout.py` | — | 四重 fail-close 门禁（正文字符守恒 `src==dst`/有 H1/无 `\n\n\n` 三连空行/`输出==输入` 且硬换行率 `>0.25` 判排版未生效；frontmatter 分支另加逐字保留）、双份实现一致性回归测试 `test_md_layout.py` |
| 图片抽取 | `pdf_assets.py` | — | PyMuPDF `fitz.Pixmap` 完整解码（合法 PNG）、<80px 装饰图过滤、同 xref 去重 |
| 图文对齐 | `pdf_aligned_md.py` | — | bbox 锚点定位 + 尾部片段匹配 + 图号按最终行序重排 |
| 渲染 MD→PDF | `zlsdcg_render_pdfs.py` | **Chrome/Playwright 渲染技术栈**（与 HTML 路线同款） | 自写 MD→HTML、CJK 字体栈、1.9 行高、中英文交界补空格；目标已存在即跳过，不覆盖既有 PDF |
| 成品校验 | `render_verify.py` | — | 行溢出（行 bbox 越界，容差 0.5pt）/ 字符守恒探针 / 空白页三项校验，调用方 fail-close 删临时文件不落盘 |
| 系列反刷 | `series_repdf.py` | — | 原件 sha1 登记留底（`data/series_pdf_originals.json`）、逐篇指纹与字数校验通过才覆盖、`.pdf.new` 后 `replace` 原子写、有失败项不覆盖资料库 |
| EPUB 出口 | `series_epub.py` | — | 手搓 EPUB3 zip，给文石 notex2 |

> 口径说明：归档与 zlsdcg 渲染对既有 PDF **绝不覆盖**；`series_repdf.py` 属「先留底+校验通过才受控覆盖原件」的反刷流程，二者不是一回事。

**分工结论**：插件提供**广度**（浏览器排版引擎、公式、图表、Mermaid、LaTeX 入口、AcroForm 表单、Office→PDF，以及可外部组合 `tesseract` 的 OCR 场景）；本项目提供**护栏深度**（双引擎提取质检、四重排版门禁、双实现回归测试、原件保护与留底、图文对齐）。插件三条创建路线**自身都不做源→成品字符守恒校验**，实测 md2pdf 静默丢内容、ReportLab 静默标题豆腐块都能通过其 `inspect`；而插件的图片裸流提取又**弱于**本项目现有 `pdf_assets.py`。因此本项目继续以自有管线为主，按需借用插件的 HTML 渲染栈与 Paged.js/公式/图表排版经验。

## 5. 可直接复用的做法

### 5.1 Chrome / Playwright 渲染配方（Python，与 `zlsdcg_render_pdfs.py` 一致）

```python
from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
    browser = pw.chromium.launch(channel="chrome")  # 直接用系统 Chrome，不下载 chromium
    page = browser.new_page()
    page.set_content(html_str, wait_until="load")
    page.pdf(path=str(tmp_pdf), format="A4", print_background=True,
             display_header_footer=False,
             margin={"top": "18mm", "bottom": "18mm", "left": "16mm", "right": "16mm"})
    browser.close()
# 落盘前先 verify_pdf(tmp_pdf, source_text=body)（render_verify.py），通过后 os.replace 原子落盘
```

### 5.2 HTML 路线中 KaTeX / Mermaid 引入与公式编号

- **KaTeX / Mermaid 由页面自行引入**（插件不内置二者库文件，只带 Paged.js）：HTML `<head>` 里用 `<link>`/`<script>` 引 CDN（如 jsDelivr 的 `katex.min.css`/`katex.min.js`/`auto-render.min.js` 与 `mermaid.min.js`）或本地 bundle，离线环境必须用本地 bundle。`html_to_pdf.js` 会自动检测 `.mermaid` 等待 SVG 稳定、自动补触发未渲染的 KaTeX；**`renderMathInElement` 不要包在 `DOMContentLoaded` 回调里**，并保证 CDN 可达。
- **公式编号用 flex 双栏而非 `float: right` / CSS counter**：

```html
<div class="eq-row"><span class="eq-body">$$E = mc^2$$</span><span class="eq-no">(1)</span></div>
<style>
.eq-row { display: flex; justify-content: space-between; align-items: center; width: 100%; }
.eq-body { flex: 1; text-align: center; } .eq-no { flex: 0 0 auto; margin-left: 1em; }
.katex-display { overflow-x: auto; }
</style>
```

- **Mermaid 约束**：`mermaid.initialize({ startOnLoad: true, theme: 'neutral', ... })`（`theme: 'neutral'` 必填）。**SVG 超过页面高度会破坏 Paged.js 分页**，出现 `undefined` 报错与空白页。默认选 `flowchart LR`（横向低风险）；`flowchart TB` 仅限 ≤6 节点、无 subgraph 的简单图；subgraph ≤3、单 subgraph 节点 ≤5、总节点 ≤12，节点文字避免 `<br>`。禁用 ECharts/Chart.js 等动态图表库（与 Paged.js 冲突），图表先出静态图。防块级溢出统一加 `pre, table, figure, img, svg, .mermaid, blockquote, .equation { max-width: 100%; }`。

### 5.3 CJK 字体策略三档

| 档位 | 适用路线 | 做法与依据 |
|---|---|---|
| 显式注册系统 TTF | ReportLab | `pdfmetrics.registerFont(TTFont('CJK', '/System/Library/AssetsV2/.../STHEITI.ttf'))`，再覆盖全部样式（含 `Title`、code）的 `fontName`。本机 `DAIMON_CJK_FONT_*` 为空，不能依赖 |
| `@font-face` 内嵌 | HTML（及 md2pdf `.ttf` 分支） | `@font-face { font-family: "CJK"; src: url("file:///.../font.ttf"); }`，或直接系统字体栈 `"PingFang SC","Songti SC","Microsoft YaHei",serif`（Chrome 渲染时系统字体栈已够用） |
| 自动探测链 | md2pdf | `find_cjk_font()` 顺序：显式参数 → `DAIMON_CJK_FONT_REGULAR` → `KIMI_CJK_FONT` → 运行时 `NotoSansSC-Regular.ttf` → 候选列表（首项 `/Library/Fonts/Arial Unicode.ttf` 本机命中）→ `fc-list`。**`.ttc` 不能走 `TTFont(name, file)`/`@font-face`**（不带 `subfontIndex` 会静默出豆腐块），md2pdf 对 `.ttc` 回退为内置 CID 字体 `STSong-Light`（字形不内嵌、靠阅读器替换） |

### 5.4 图文对齐定位算法（`scripts/pdf_aligned_md.py`）

1. 用 PyMuPDF `page.get_image_info()` 取每张图的 `bbox`，在同页文本块中取**位于图上方、纵坐标最近**的文本块作为 `anchor_text`。
2. 对锚文本归一化（去空白与标点）后，按尾部片段长度 **`(30, 20, 14, 10, 8, 6, 4)`** 依次降级，在 MD 正文行内做包含匹配，插到首个命中行之后；长度 <4 不匹配以防误配。
3. 无锚点（纯图页）或未命中的图按页序追加到对应行末尾，避免丢图。所有插入完成后，按**最终文档行序**统一重排图号（引用格式 `![<title> 图N](_assets/<file>)`）。已知降级案例：JM4 有 5 张纯图页图落文首。

## 6. 存档库现状基线（2026-12-31 全库盘点）

全库合计 **5499 个 PDF、2.3GB、0 个打开错误**。口径：「含图 PDF」按源 PDF 是否含嵌入图统计，「MD 含图率」按已生成对应 MD 中含图篇数统计：

| 目录 | PDF 数 | 含图 PDF | 对应 MD 含图情况 |
|---|---|---|---|
| 周先生的茶馆四代目 | 2796 | 1856 (66%) | 抽样 400 篇：353 篇有图（88.25%） |
| 历史学习资料（JM 系列） | 1172 | 仅 2 个（JM4、JM677） | 原 0%（源 PDF 本就基本无图），2026-12-31 已补齐为图文对齐 |
| C++学习材料 | 196 | 64 | 67/228 篇（29.4%），图片引用与 PDF 图数一一对应（91 图 ↔ 91 引用） |
| Python学习材料 | 1296 | 5 | 5/1305 篇（0.4%），内容本就纯文字（7 图 ↔ 6 引用，缺 1 为无单篇 MD 的合订卷 `Python学习材料22-32.pdf`） |

**关键结论：不需要全量反刷**。MD 已完整承载 PDF 全部图文信息，全量反刷只是把同样内容重排渲染一遍、边际信息增量近零，却要动用 2.3GB 存档库原件的覆盖写入链路（原件留底与校验成本全由重链路承担）。只对新增/返修个案按需处理即可，例行维护勿跑 `series_update.py --full`。

## 7. 本次实测的已知缺陷清单（排障先查这里）

| 位置 / 路线 | 缺陷现象 | 根因 | 检出与规避 |
|---|---|---|---|
| HTML / 公式编号 | `[FAIL]` `(1)` 错位到后一个公式旁、`(2)` 掉到下方 | `html.md` 示例的 `float: right` 经 Paged.js DOM 重排后失效 | 看 contact sheet；改用 flex `space-between` 布局，禁用 `float` 编号 |
| HTML / CSS | `[WARN]` `counter(...)` 编号错乱或脚本告警；`leader()` 整条 `content` 被丢弃 | Paged.js 分页重排 DOM 破坏 CSS counter；本地 polyfill 未实现 `leader()` | 编号用 `data-label` 或显式文本；目录页码用 `target-counter()` 不加 `leader()` |
| HTML / Mermaid | `[FAIL]` 图过高时报 `undefined`、出现空白页 | SVG 超页高破坏 Paged.js 分页 | 用 `flowchart LR`、限节点数；跑 `inspect` 并人工看 contact sheet |
| HTML / 脚本加载 | `[FAIL]` 公式原样显示 `$...$` | CDN 不可达，或把 `renderMathInElement` 包进 `DOMContentLoaded` | 检查网络或用本地 bundle；顶层直接调 `renderMathInElement` |
| md2pdf（xhtml2pdf） | `[FAIL]` 行右边界 597/596pt > 595.28pt，句尾被视觉硬截断，但文本层、页数、inspect 全过 | xhtml2pdf 无浏览器级真回流、行宽超页宽 | `render_verify.py` 的 `check_overflow`（行 bbox 比页边界）+ 字符守恒探针，fail-close 不落盘 |
| ReportLab | `[FAIL]` 中文标题/代码块成黑方块，但正文中文字符正常 | `styles['Title']` 默认 Helvetica、code 默认 Courier 不含中文字形 | 显式注册 TTF 并覆盖所有样式 `fontName`；核对成品文本提取与渲染图 |
| 字体配置（ReportLab / md2pdf） | `[FAIL]` ReportLab 按文档模板因 `DAIMON_CJK_FONT_REGULAR` 为空直接报错；md2pdf 若用 `.ttc` 走 `@font-face` 会静默豆腐块 | Daimon 变量只在 Daimon 运行时注入；xhtml2pdf 的 `@font-face` 加载器调 `TTFont(name, file)` 不带 `subfontIndex` 导致 `.ttc` 加载失败 | ReportLab 传系统 `.ttf`（如 `STHEITI.ttf`）显式路径；`.ttc` 不走 `@font-face`（md2pdf 已自动回退 CID `STSong-Light`） |
| 依赖 / Node Playwright | `[FAIL]` 任意 cwd 下 `require('playwright')` 抛 `MODULE_NOT_FOUND` | 全局 npm 包不在 Node 默认模块搜索路径 | 复用 `scripts/browser_helper.js` 的 `loadPlaywright()` 或改用 Python `playwright` |
| 插件 `cmd_extract.py` | `[WARN]` 抽出的图非合法 PNG 打不开或数据异常 | 直接写 `obj.read_raw_bytes()` 的 `/XObject` 原始编码流，未做滤镜/色彩空间解码 | 改用 `fitz.Pixmap(doc, xref)` 解码并转 sRGB（同 `scripts/pdf_assets.py`） |
| 插件 `inspect` | `[WARN]` 报告全绿但成品有截断/丢字/黑方块 | 仅基于 `pypdfium2` 渲染墨水率（阈值 0.003）与稀疏页检测 | 人工看 `contact-sheet.png` + `render_verify.py` 行溢出/守恒/空白页三检 |

> 未覆盖范围（诚实声明）：LaTeX 路线因本机未装 `tectonic` 未实测；Process 的 Office→PDF、AcroForm 表单填写本轮只核实了依赖与入口，未逐项跑功能回归。
