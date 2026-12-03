#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""系列管线的增量清单（唯一状态源）。

记录两类指纹：
- sources：源 PDF 的文件哈希，用于判断「是否需要重新转 Markdown」；
- pdfs：某 PDF 当前内容（篇目正文 + 配图清单）的哈希，用于判断「是否需要重新排版 PDF」。

清单落在 project-zhou/data/series_manifest.json（gitignore）。
"""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).parent.parent
PATH = ROOT / "data" / "series_manifest.json"


def _blank() -> dict:
    return {"sources": {}, "pdfs": {}}


def load() -> dict:
    if PATH.exists():
        try:
            data = json.loads(PATH.read_text(encoding="utf-8"))
        except Exception:
            data = _blank()
    else:
        data = _blank()
    data.setdefault("sources", {})
    data.setdefault("pdfs", {})
    return data


def save(data: dict):
    PATH.parent.mkdir(parents=True, exist_ok=True)
    PATH.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")


def file_hash(path: Path) -> str:
    h = hashlib.sha1()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def text_hash(parts) -> str:
    h = hashlib.sha1()
    for p in parts:
        h.update(str(p).encode("utf-8"))
        h.update(b"\x00")
    return h.hexdigest()
