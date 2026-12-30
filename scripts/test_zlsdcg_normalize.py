#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""zlsdcg 知识库正文归一化回归测试（独立可运行）。

用法（项目根目录执行）：
    env -u PYTHONPATH /usr/bin/python3 scripts/test_zlsdcg_normalize.py

退出码 0 = 全部通过；非 0 = 有用例失败。

背景：2026-12-25 知识库批量把外链改写成 Obsidian wikilink 形式
`[[raw/articles/.../标题.md|显示文字]]`，而 `to_plain_text()` 原本只处理
`[文字](url)`，不处理 `[[...]]`，导致知识库正文里残留 `raw/articles/...|显示文字`
片段，与站点正文哈希失配，本应精确重复的文章掉出 duplicate_exact、被迫人工复核。
本脚本锁定 wikilink 归一行为，并锁定既有 markdown 归一行为不被破坏。
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from zlsdcg_index_kb import to_plain_text  # noqa: E402

FAILED = []


def check(name, got, expected):
    """断言实际输出等于期望输出；失败打印 [FAIL] 与期望/实际。"""
    if got == expected:
        print("[OK] %s" % name)
        return True
    FAILED.append(name)
    print("[FAIL] %s" % name)
    print("       期望: %r" % (expected,))
    print("       实际: %r" % (got,))
    return False


def check_true(name, cond, detail=""):
    if cond:
        print("[OK] %s" % name)
        return True
    FAILED.append(name)
    print("[FAIL] %s" % name)
    if detail:
        print("       %s" % detail)
    return False


def main():
    # --- wikilink 归一 ---
    out = to_plain_text("[[raw/articles/x/20240101_标题.md|显示文字]]")
    check_true(
        "wikilink 带显示文字 → 只剩显示文字",
        out == "显示文字" and "raw/articles" not in out,
        "期望 '显示文字'，实际 %r" % (out,),
    )

    out = to_plain_text("[[raw/articles/x/20240101_标题.md]]")
    check_true(
        "wikilink 不带显示文字 → 只剩目标串",
        out == "raw/articles/x/20240101_标题.md",
        "期望 'raw/articles/x/20240101_标题.md'，实际 %r" % (out,),
    )

    out = to_plain_text("见 [[raw/articles/x/a.md|甲文]] 与 [[raw/articles/x/b.md]] 两处")
    check_true(
        "wikilink 与普通链接混合",
        "甲文" in out and "raw/articles/x/b.md" in out and "[[" not in out
        and "]]" not in out and "](" not in out,
        "实际 %r" % (out,),
    )

    # --- 既有 markdown 行为不变 ---
    check("普通 markdown 链接", to_plain_text("[文字](https://example.com)"), "文字")
    check("图片", to_plain_text("![图](url)"), "")
    check("加粗", to_plain_text("**加粗**"), "加粗")
    check("表格分隔行不残留内容", to_plain_text("|---|---|"), "")
    out = to_plain_text("```python\nx = 1\n```")
    check_true(
        "代码块围栏去除",
        "x = 1" in out and "```" not in out,
        "实际 %r" % (out,),
    )
    check("行内代码", to_plain_text("行内 `x` 码"), "行内 x 码")

    # --- 不变性：不含 wikilink 的输入，输出必须与固定基线完全一致 ---
    check(
        "不变性·普通段落",
        to_plain_text("这是 [文字](https://example.com) 段落。"),
        "这是 文字 段落。",
    )
    check(
        "不变性·标题与加粗",
        to_plain_text("# 标题\n\n正文 **加粗** 与 `代码`。"),
        "标题\n\n正文 加粗 与 代码。",
    )
    check(
        "不变性·表格",
        to_plain_text("| 列一 | 列二 |\n|---|---|\n| a | b |"),
        "| 列一 | 列二 |\n\n| a | b |",
    )
    check(
        "不变性·图片与链接",
        to_plain_text("![图](https://example.com/a.png)\n\n行内 `x` 与 [链接](https://e.com)"),
        "\n\n行内 x 与 链接",
    )
    check(
        "不变性·列表与引用",
        to_plain_text("- 第一条\n- 第二条\n\n> 引用"),
        "第一条\n第二条\n引用",
    )

    # --- 汇总 ---
    if FAILED:
        print("[FAIL] 共 %d 个用例失败：%s" % (len(FAILED), ", ".join(FAILED)))
        return 1
    print("[OK] 全部用例通过")
    return 0


if __name__ == "__main__":
    sys.exit(main())
