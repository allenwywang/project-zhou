"""
PDF 输出校验器（render_verify.py）

用途：给任何「Markdown → PDF」渲染链补一道**输出侧**校验，堵住静默裁剪 /
掉字这类「渲染成功但成品有缺陷」的漏洞。

为什么需要它（2026-12-31 实测依据）：
  - xhtml2pdf 路线实测出现**行宽溢出裁剪**：文本右边界 597pt / 596pt，
    超出 A4 页宽 595.28pt，视觉上句子被硬截断（"就是在写盘之" 后断掉），
    但 PDF 文本层仍可提取、文件能正常打开、页数正确 —— 结构检查完全查不出。
  - 插件自带的 inspect 只做**像素级墨水率/稀疏页**检查，同样查不出行溢出。
  - Chrome 路线（zlsdcg_render_pdfs.py）实测 0 越界行，因为浏览器有真回流；
    但只要换渲染器、或 CSS 改动引入固定宽度，溢出随时可能复发。

三类检查（全部只读，不修改 PDF）：
  1. 行溢出（overflow）  — 文本行 bbox 超出页边界 → 视觉裁剪
  2. 字符守恒（conservation）— 源正文探针是否都在 PDF 文本层
  3. 空白页（blank）       — 文本层与图墨水均为空的页

只读、不写盘；判定结果以 (ok, reasons) 返回，由调用方决定是否阻断。

用法：
    from render_verify import verify_pdf
    ok, reasons = verify_pdf(pdf_path, source_text=md_body)
"""

from __future__ import annotations

import re
from pathlib import Path
from typing import Optional

try:
    import fitz  # PyMuPDF
except ImportError as e:  # pragma: no cover
    raise SystemExit("[ERROR] 缺少依赖 PyMuPDF: %s" % e)


# 允许的浮点误差（pt）。渲染引擎的行 bbox 常有亚像素误差。
EPSILON = 0.5


def _norm(s: str) -> str:
    """归一化：去掉所有空白，用于内容比对。"""
    return re.sub(r"\s+", "", s)


def _strip_md(s: str) -> str:
    """去掉常见 Markdown 标记，只留可见文本。"""
    # 先剔除 YAML frontmatter（渲染器会剥掉它，不该参与正文比对）
    s = re.sub(r"\A---\n.*?\n---\n", "", s, flags=re.S)
    # 剔除脚注定义行（渲染器会转成参考文献列表，正文里不出现原样定义）
    s = re.sub(r"(?m)^\s*\[\^[^\]]+\]:.*$", "", s)
    s = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", s)      # 图片
    # Obsidian wiki 链接：渲染器 zlsdcg_render_pdfs.py 只输出显示名（无显示名取路径
    # 末段、去 .md）。两侧规则不一致会让探针误报（2026-12-31 实测 2 篇被拦）。
    s = re.sub(r"\[\[([^\]|]+)(?:\|([^\]]*))?\]\]",
               lambda m: (m.group(2) or "").strip()
               or re.sub(r"\.md$", "", m.group(1).strip().split("/")[-1]),
               s)
    s = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", s)   # 链接留文字
    s = re.sub(r"^\s{0,3}#{1,6}\s+", "", s, flags=re.M)  # 标题
    s = re.sub(r"^\s{0,3}>\s?", "", s, flags=re.M)   # 引用
    s = re.sub(r"^\s{0,3}[-*+]\s+", "", s, flags=re.M)   # 无序列表
    s = re.sub(r"^\s{0,3}\d+\.\s+", "", s, flags=re.M)   # 有序列表
    # 剔除行内脚注标记（渲染后变成上标编号，文本层不再是原样）
    s = re.sub(r"\[\^[^\]]+\]", "", s)
    # 只剥离成对强调标记；渲染器可能把不成对的 * 原样输出，
    # 两侧规则必须一致，否则探针误报（实测 zlsdcg 会输出字面 "*斜体*"）。
    # 反斜杠转义的星号（a\*b）表示字面星号，不剥离。
    s = re.sub(r"(?<!\\)\*\*(.+?)\*\*", r"\1", s, flags=re.S)
    s = re.sub(r"(?<!\\)(?<!\*)\*([^*\n]+)\*(?!\*)", r"\1", s)
    s = re.sub(r"__(.+?)__", r"\1", s, flags=re.S)
    s = re.sub(r"`([^`\n]+)`", r"\1", s)               # 行内代码保留内容
    s = re.sub(r"~~(.+?)~~", r"\1", s)                 # 删除线
    s = re.sub(r"^\s*\|.*\|\s*$", "", s, flags=re.M)  # 表格行
    return s


def check_overflow(doc, tol: float = EPSILON) -> list[str]:
    """检测文本行超出页面边界（视觉裁剪的根因）。

    返回每条溢出的描述；空列表表示无溢出。
    """
    issues = []
    for pno, page in enumerate(doc, 1):
        rect = page.rect
        for block in page.get_text("dict").get("blocks", []):
            for line in block.get("lines", []):
                bbox = line["bbox"]
                text = "".join(s.get("text", "") for s in line.get("spans", []))
                if not text.strip():
                    continue
                over_right = bbox[2] - rect.x1
                over_left = rect.x0 - bbox[0]
                over_bottom = bbox[3] - rect.y1
                if over_right > tol or over_left > tol or over_bottom > tol:
                    issues.append(
                        "P%d 行溢出（右超 %.1fpt / 左超 %.1fpt / 下超 %.1fpt）: %s"
                        % (pno, max(0.0, over_right), max(0.0, over_left),
                           max(0.0, over_bottom), text.strip()[:40])
                    )
    return issues


def check_blank_pages(doc) -> list[str]:
    """检测文本层与图片均为空的页。"""
    issues = []
    for pno, page in enumerate(doc, 1):
        if page.get_text().strip():
            continue
        if page.get_images(full=True):
            continue
        issues.append("P%d 空白页（无文本无图片）" % pno)
    return issues


def check_conservation(doc, source_text: str, min_probe_len: int = 12,
                       probe_count: int = 8) -> list[str]:
    """字符守恒：取源正文最长的若干句做探针，检查是否都在 PDF 文本层。

    只检查「文本层是否存在」，不判断视觉裁剪（那是 overflow 的职责）。
    """
    if not source_text:
        return []
    body = _strip_md(source_text)
    # 按中文句读切句，保留足够长度做探针
    sents = [s.strip() for s in re.split(r"[\n。！？!?；;]", body)]
    cands = sorted({s for s in sents if len(_norm(s)) >= min_probe_len},
                   key=lambda s: -len(_norm(s)))[:probe_count]
    if not cands:
        return []
    got = _norm("".join(p.get_text() for p in doc))
    issues = []
    for s in cands:
        probe = _norm(s)[:30]
        if probe and probe not in got:
            issues.append("正文探针缺失: %s" % s.strip()[:40])
    return issues


def verify_pdf(pdf_path: Path, source_text: Optional[str] = None,
               check_conservation_flag: bool = True,
               blank_tol: bool = True) -> tuple[bool, list[str]]:
    """对已生成的 PDF 做输出侧校验。

    返回 (ok, reasons)。ok=False 表示存在硬缺陷，调用方应阻断交付。
    """
    pdf_path = Path(pdf_path)
    reasons: list[str] = []
    if not pdf_path.exists():
        return False, ["PDF 不存在: %s" % pdf_path]

    doc = fitz.open(str(pdf_path))
    try:
        if doc.page_count == 0:
            return False, ["PDF 无页面"]
        overflow = check_overflow(doc)
        reasons.extend(overflow)
        if blank_tol:
            reasons.extend(check_blank_pages(doc))
        if check_conservation_flag and source_text:
            reasons.extend(check_conservation(doc, source_text))
    finally:
        doc.close()

    return (not reasons), reasons


def format_report(pdf_path: Path, ok: bool, reasons: list[str]) -> str:
    """人类可读的回执（ASCII 状态标记，见 AGENTS.md §7.3）。"""
    lines = ["[OK] %s" % pdf_path if ok else "[FAIL] %s" % pdf_path]
    for r in reasons:
        lines.append("    - %s" % r)
    return "\n".join(lines)


if __name__ == "__main__":
    import argparse
    import sys

    ap = argparse.ArgumentParser(description="PDF 输出校验（溢出/空白页/字符守恒）")
    ap.add_argument("pdf", help="待校验 PDF 路径")
    ap.add_argument("--source", help="源 Markdown 文件（可选，做字符守恒）")
    ap.add_argument("--no-conservation", action="store_true")
    args = ap.parse_args()

    src = None
    if args.source:
        src = Path(args.source).read_text(encoding="utf-8")
    ok, rs = verify_pdf(Path(args.pdf), source_text=src,
                        check_conservation_flag=not args.no_conservation)
    print(format_report(Path(args.pdf), ok, rs))
    sys.exit(0 if ok else 1)
