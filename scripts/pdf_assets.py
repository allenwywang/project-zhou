"""
PDF 内嵌图片抽取（pdf_assets.py）

从 PDF 里抽出内嵌图片并落成 PNG，供 Markdown 引用。

背景（2026-12-31）：
  - `series_to_md.py` 原本自带 `extract_images()`，只服务「系列」通道；
    JM 通道（`pdf_to_md.py`）没有图片抽取能力，PDF 里的图会整个丢掉。
  - 本模块把该逻辑提取为共享实现，两条通道共用同一套规则，避免漂移。

为什么不用插件（kimi-pdf）的 `cmd_extract.py`：
  插件走 pikepdf 直接写 `/XObject` 的原始流字节（`read_raw_bytes()`），
  `/FlateDecode` 的结果未必是合法 PNG 编码。本模块用 PyMuPDF 的
  `fitz.Pixmap(doc, xref)` 走完整解码，输出必定是合法 PNG。

过滤规则：
  - 跳过宽或高 < 80px 的图（页眉图标、emoji、分隔线等装饰件）；
  - 同一 xref 只导出一次（跨页复用同一图对象时不重复落盘）；
  - CMYK / 带 alpha 的色彩空间统一转 sRGB。

用法：
    from pdf_assets import extract_images
    names = extract_images(pdf_path, out_dir, stem)
"""

from __future__ import annotations

from pathlib import Path
from typing import Iterable, Optional

try:
    import fitz  # PyMuPDF
except ImportError as e:  # pragma: no cover
    raise SystemExit("[ERROR] 缺少依赖 PyMuPDF: %s" % e)


# 装饰性小图的判定阈值（宽或高小于此值视为非内容图）
MIN_DIM = 80


def extract_images(pdf_path: Path, out_dir: Path, stem: str,
                   page_filter: Optional[Iterable[int]] = None,
                   min_dim: int = MIN_DIM) -> list[str]:
    """抽取 PDF 内嵌图片到 out_dir，返回落盘文件名列表（按出现顺序）。

    page_filter: 只导出这些页码（0-based），None 表示全部页。
    min_dim:     小于该边长的图按装饰件跳过。
    """
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    doc = fitz.open(str(pdf_path))
    names: list[str] = []
    seen: set[int] = set()
    try:
        for pno, page in enumerate(doc):
            if page_filter is not None and pno not in page_filter:
                continue
            for idx, img in enumerate(page.get_images(full=True)):
                xref = img[0]
                if xref in seen:
                    continue
                seen.add(xref)
                try:
                    pix = fitz.Pixmap(doc, xref)
                    # 跳过页眉图标、emoji、分隔线等装饰性小图
                    if pix.width < min_dim or pix.height < min_dim:
                        continue
                    if pix.n - pix.alpha >= 4:
                        pix = fitz.Pixmap(fitz.csRGB, pix)
                    name = "%s_p%02d_%02d.png" % (stem, pno + 1, idx + 1)
                    pix.save(str(out_dir / name))
                    names.append(name)
                except Exception:
                    continue
    finally:
        doc.close()
    return names


def image_refs(title: str, names: list[str], assets_rel: str = "_assets") -> list[str]:
    """生成 Markdown 图片引用行（与 series_to_md.py 的既有写法一致）。"""
    refs = [""]
    refs.extend("![%s 图%d](%s/%s)" % (title, i + 1, assets_rel, nm)
                for i, nm in enumerate(names))
    return refs
