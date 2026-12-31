#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""存量 JM 系列 Markdown 排版门禁只读巡检（不修改任何知识库文件）。

用法（AGENTS.md §7.6）：
    cd scripts && env -u PYTHONPATH /usr/bin/python3 check_stock_layout.py

退出码：0 = 全部通过 layout() 门禁；1 = 存在失败项。
"""
import sys
from pathlib import Path

SCRIPTS = Path(__file__).parent
KB_JM_DIR = (SCRIPTS.parent.parent / "历史学习资料" / "历史学习"
             / "raw" / "articles" / "茶馆杂谈" / "JM系列")

sys.path.insert(0, str(SCRIPTS))
import md_layout  # noqa: E402


def main():
    if not KB_JM_DIR.is_dir():
        print("[FAIL] 目录不存在: %s" % KB_JM_DIR)
        return 2
    files = sorted(KB_JM_DIR.rglob("*.md"))
    passed = 0
    failed = []
    for p in files:
        text = p.read_text(encoding="utf-8")
        _, report = md_layout.layout(text, p.name)
        if report["ok"] is True:
            passed += 1
        else:
            failed.append((p.relative_to(KB_JM_DIR), report["reasons"]))

    print("RULE_VERSION: %s" % md_layout.RULE_VERSION)
    for rel, reasons in failed[:50]:
        print("[FAIL] %s | %s" % (rel, "; ".join(reasons)))
    if len(failed) > 50:
        print("[WARN] 其余 %d 个失败文件未逐条展开" % (len(failed) - 50))
    print("[OK] 通过 %d / 失败 %d（共 %d）" % (passed, len(failed), len(files)))
    return 0 if not failed else 1


if __name__ == "__main__":
    sys.exit(main())
