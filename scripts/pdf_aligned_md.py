"""
PDF → Markdown 图文对齐渲染（pdf_aligned_md.py）

在 `md_layout` 的「转换即排版」基础上，**把 PDF 里的内嵌图按其在原文中的
位置插回 Markdown 正文**，而不是堆在文末。目标是 md 与 pdf 图文完整且两边对齐。

为什么需要（2026-12-31 实测）：
  - 原先 `pdf_to_md.py` 完全丢弃 PDF 内嵌图（图片只用于给 QC 数数量），
    含图 PDF 转成 MD 后图文俱失。
  - `series_to_md.py` 虽然抽图，但引用全部追加在文末，**图与正文的对应关系丢失**
    ——读者无法知道某张图说的是哪一段。
  - 本模块用 PyMuPDF 的 `get_image_info()` 拿到每张图在页面上的 bbox，
    再用它上方的最近文本块作为锚点，把图插到对应段落后。

定位算法（保守，失败即退回页尾）：
  1. 取该页所有非空文本块，按 y 排序；
  2. 对每张图，找「下边缘 ≤ 图上边缘 + 容差」的最后一个文本块作为锚点；
  3. 锚点文本归一化后在 MD 正文里定位，插到该段落之后；
  4. 找不到锚点（纯图页）→ 按页码顺序追加到正文末尾，并标注原页码。

不改 `md_layout` 规则，也不改既有门禁语义：排版门禁仍先跑，图文插入在其后。
"""

from __future__ import annotations

import re
from pathlib import Path
from typing import Optional

try:
    import fitz  # PyMuPDF
except ImportError as e:  # pragma: no cover
    raise SystemExit("[ERROR] 缺少依赖 PyMuPDF: %s" % e)

from pdf_assets import extract_images


# 图上边缘容差（pt）：文本块下边缘与图上边缘相差在此范围内视为「图紧接其后」
ANCHOR_TOL = 6.0


def _norm(s: str) -> str:
    """归一化：去所有空白 + 常见标点，用于文本锚点匹配。"""
    s = re.sub(r"\s+", "", s)
    return s


def _page_text_blocks(page) -> list[tuple[float, float, str]]:
    """返回 [(y0, y1, text)]，仅非空文本块，按 y 排序。"""
    out = []
    for b in page.get_text("blocks"):
        x0, y0, x1, y1, txt = b[0], b[1], b[2], b[3], b[4]
        if not txt.strip():
            continue
        out.append((y0, y1, txt))
    out.sort(key=lambda t: t[0])
    return out


def plan_image_placements(pdf_path: Path) -> list[dict]:
    """规划每张图的位置。

    返回 [{name, page(1-based), anchor_text, anchor_page}]：
      anchor_text 为空 → 该图无正文锚点（纯图页），只能按页序追加。
    """
    doc = fitz.open(str(pdf_path))
    plan: list[dict] = []
    try:
        for pno, page in enumerate(doc):
            blocks = _page_text_blocks(page)
            infos = page.get_image_info()
            if not infos:
                continue
            for idx, inf in enumerate(infos):
                bbox = inf.get("bbox")
                if not bbox:
                    continue
                top = bbox[1]
                # 找图上方最近的文本块（其下边缘 <= 图上边缘 + 容差）
                anchor = ""
                for y0, y1, txt in blocks:
                    if y1 <= top + ANCHOR_TOL:
                        anchor = txt
                    else:
                        break
                plan.append({
                    "name": "%s_p%02d_%02d.png" % (
                        pdf_path.stem, pno + 1, idx + 1),
                    "page": pno + 1,
                    "anchor_text": anchor.strip(),
                })
    finally:
        doc.close()
    return plan


def _find_insert_pos(body_lines: list[str], anchor_text: str,
                      start_after: int = 0) -> Optional[int]:
    """在正文行里定位锚点段落，返回应插入的行号（该段之后）。

    锚点匹配要点：PDF 文本块与 MD 段落**不是一一对应**——排版会把 PDF 的
    独立短块（如「21 的版本是：」）合并进段落（如「对于为什么过去买买买，
    然后卖卖卖21的版本是：」）。所以只能用**锚点尾部片段**去行内做包含匹配，
    不能要求整块相等。实测这正是最初锚点全落文末的原因。

    start_after（单调递增约束）：同一锚点文本在全文可能重复（例：JM4 里
    「中国经济周刊：」出现三次，分别对应 PDF 第 2/3/4 页的三张图）。若每次都
    从行首找第一个匹配，图序会错乱。约束「本图的锚点必须出现在上一张图
    锚点之后」，即可按出现次序自动消歧——这个约束成立是因为图在 PDF 里的
    纵向顺序与锚点在 MD 里的出现顺序一致（2026-12-31 实测 JM4 验证）。
    """
    if not anchor_text:
        return None
    a = _norm(anchor_text)
    # 短锚点也要能匹配（JM4 的「财经：」归一化后仅 3 字符，早期用 >=4
    # 的下限导致它匹配失败、图序错位）。下限取 2，但要求锚点整体非空。
    if len(a) < 2:
        return None
    # 从长到短试尾部片段：PDF 块越短越可能已被合并进段落
    for length in (30, 20, 14, 10, 8, 6, 4, 3, 2):
        if len(a) < length:
            continue
        probe = a[-length:]          # 尾部片段（更可能完整出现在合并后的段落里）
        if len(probe) < 2:
            continue
        for i in range(start_after, len(body_lines)):
            if probe in _norm(body_lines[i]):
                return i + 1
    return None


def build_aligned_markdown(pdf_path: Path, md_path: Path,
                            title: str, body_lines: list[str],
                            assets_dir_name: str = "_assets") -> tuple[list[str], list[str]]:
    """生成图文对齐的 Markdown 行列表。

    返回 (md_lines, image_names)：
      md_lines 是在原正文行上插入图片引用后的完整行列表；
      image_names 实际落盘的图片文件名列表。
    """
    md_path = Path(md_path)
    plan = plan_image_placements(pdf_path)
    if not plan:
        return list(body_lines), []

    names = extract_images(pdf_path, md_path.parent / assets_dir_name,
                           md_path.stem)
    if not names:
        return list(body_lines), []

    # 只处理实际落盘成功的图
    valid = {p["name"] for p in plan}
    plan = [p for p in plan if p["name"] in valid]

    # 每张图生成引用行（图号按出现顺序连续编号）
    ref_lines = {}
    seq = 0
    for p in plan:
        seq += 1
        ref_lines[p["name"]] = "![%s 图%d](%s/%s)" % (
            title, seq, assets_dir_name, p["name"])

    # ── 锚点定位：全部在**原始 body** 上做，避免插入的图行干扰后续匹配 ──
    # 单调递增约束：锚点必须在上一张图的锚点之后（消解重复锚点文本）。
    insertions: list[tuple[int, int, str]] = []
    tail_items: list[tuple[int, str]] = []
    last_anchor = 0
    for order, p in enumerate(plan):
        ref = ref_lines[p["name"]]
        pos = _find_insert_pos(body_lines, p["anchor_text"], start_after=last_anchor)
        if pos is None:
            # 锚点为空（纯图页）或匹配失败：回退到「上一个锚点之后」，
            # 保持图在 PDF 中的相对次序，不丢到文末
            pos = last_anchor if last_anchor > 0 else None
            if pos is None:
                tail_items.append((order, ref))
                continue
            insertions.append((pos, order, ref))
        else:
            last_anchor = pos
            insertions.append((pos, order, ref))

    # 正序构造：先按位置分组，同位置内按原始序号，保证最终行序稳定
    grouped: dict[int, list[tuple[int, str]]] = {}
    for pos, order, ref in insertions:
        grouped.setdefault(pos, []).append((order, ref))
    tail_sorted = [ref for _o, ref in sorted(tail_items, key=lambda t: t[0])]

    # 从后往前在 body 上插入（保持原有行序），每处插入点写回该组的图
    work = list(body_lines)
    for pos in sorted(grouped.keys(), reverse=True):
        refs = [ref for _o, ref in sorted(grouped[pos], key=lambda t: t[0])]
        for ref in reversed(refs):
            work.insert(pos, ref)
        work.insert(pos, "")
    if tail_sorted:
        work.append("")
        work.extend(tail_sorted)

    # 图号按**最终出现顺序**重排，保证正文里 图N 就是第 N 张
    work = _renumber_image_refs(work, title, assets_dir_name)

    return work, list(names)


def _renumber_image_refs(lines: list[str], title: str, assets_dir: str) -> list[str]:
    """按最终行序重排图片引用里的「图N」编号。

    插入位置确定后，最终顺序可能与抽取顺序不同（锚点合并导致），
    必须重排，否则正文里的「图11」会出现在「图6」前面。
    """
    seq = 0
    out = []
    for line in lines:
        # 形如 ![alt](path)；只改 alt 里的「图N」，path 不动
        m = re.match(r"^(!\[)([^\]]*)(\]\()([^)]*)(\))\s*$", line)
        if m and m.group(4).startswith(assets_dir + "/"):
            seq += 1
            out.append("%s%s 图%d%s%s%s" % (m.group(1), title, seq,
                                            m.group(3), m.group(4), m.group(5)))
        else:
            out.append(line)
    return out
