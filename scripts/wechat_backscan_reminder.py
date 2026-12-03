#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""微信遗漏回扫提醒（只读状态 + 显式完成登记）。

用途：个人站同步入口（run_zlsdcg_sync.sh）在 prepare / publish 开头提醒
「距上次微信回扫已超过 30 天，请做一次最近 35 天的遗漏回扫」。

硬边界：
  - 只读状态文件、写一个完成登记文件；不碰 hosts、不启动微信、不抓包。
  - 提醒失败不得阻断个人站同步（调用方只输出 [WARN] 并继续）。
  - 状态缺失 / 损坏 → 判定为到期（[DUE]）：不知道上次何时回扫 = 最坏情况。
  - 只有真实错误（如状态写不进去）才返回非零退出码。

用法：
    python3 wechat_backscan_reminder.py status
    python3 wechat_backscan_reminder.py mark-done

环境变量：
    WECHAT_BACKSCAN_STATE_FILE  仅供隔离验证覆盖状态文件路径
"""
import argparse
import json
import os
import shlex
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_STATE_FILE = PROJECT_ROOT / "data" / "wechat_archive" / "backscan_state.json"
STATE_FILE_ENV = "WECHAT_BACKSCAN_STATE_FILE"

INTERVAL_SECONDS = 30 * 86400
RANGE_DAYS = 35

# 打印给用户复制的命令必须自带解释器与工作目录，不依赖脚本的执行位或当前 shell 环境：
#   - 解释器固定 /usr/bin/python3（项目 §7.6：AI 会话统一 env -u PYTHONPATH）
#   - DOC_INGEST_WORKDIR 固定指向项目根，否则微信管线会写到 ~/.doc-ingest 而不是本项目
PYTHON_BIN = "/usr/bin/python3"
BACKSCAN_FETCH = PROJECT_ROOT / ".claude" / "skills" / "doc-ingest" / "scripts" / "wechat_client_fetch.py"
SELF_PATH = Path(__file__).resolve()


def python_prefix():
    return "env -u PYTHONPATH %s" % PYTHON_BIN


def fetch_command():
    return ("DOC_INGEST_WORKDIR=%s %s %s fetch --since-days %d"
            % (shlex.quote(str(PROJECT_ROOT)), python_prefix(),
               shlex.quote(str(BACKSCAN_FETCH)), RANGE_DAYS))


def mark_done_command():
    override = os.environ.get(STATE_FILE_ENV)
    prefix = ""
    if override:
        prefix = "%s=%s " % (STATE_FILE_ENV, shlex.quote(str(Path(override).expanduser())))
    return "%s%s %s mark-done" % (prefix, python_prefix(), shlex.quote(str(SELF_PATH)))


def state_file():
    override = os.environ.get(STATE_FILE_ENV)
    if override:
        return Path(override).expanduser()
    return DEFAULT_STATE_FILE


def now_utc():
    return datetime.now(timezone.utc)


def parse_completed_at(raw):
    """解析 last_completed_at；不可解析返回 None。"""
    if not isinstance(raw, str) or not raw.strip():
        return None
    text = raw.strip()
    if text.endswith(("Z", "z")):
        text = text[:-1] + "+00:00"
    try:
        stamp = datetime.fromisoformat(text)
    except ValueError:
        return None
    if stamp.tzinfo is None:
        stamp = stamp.replace(tzinfo=timezone.utc)
    return stamp.astimezone(timezone.utc)


def read_state(path):
    """返回 (last_completed_at 或 None, 原因)。原因非空表示状态不可用。

    任何形式的损坏（不存在、非 UTF-8、JSON 非法、顶层非对象、字段缺失/不可解析）
    都归为「状态不可用」→ 到期，而不是脚本错误。
    """
    try:
        raw = path.read_bytes()
    except FileNotFoundError:
        return None, "尚无回扫完成登记"
    except OSError as exc:
        return None, "状态文件读取失败（%s）" % (exc.strerror or exc)
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError:
        return None, "状态文件损坏（非 UTF-8 编码）"
    try:
        data = json.loads(text)
    except ValueError:
        return None, "状态文件损坏（JSON 解析失败）"
    if not isinstance(data, dict):
        return None, "状态文件损坏（顶层不是对象）"
    completed = parse_completed_at(data.get("last_completed_at"))
    if completed is None:
        return None, "状态文件损坏（缺少可解析的 last_completed_at）"
    return completed, ""


def _print_due(detail):
    print("[DUE] 微信遗漏回扫已到期（%s）" % detail)
    print("       回扫命令: %s" % fetch_command())
    print("       完成登记: %s" % mark_done_command())
    return 0


def cmd_status(_args):
    path = state_file()
    completed, reason = read_state(path)
    if completed is None:
        return _print_due(reason)
    age_seconds = (now_utc() - completed).total_seconds()
    age_days = age_seconds / 86400.0
    if age_seconds < 0:
        # 未来时间戳：状态异常（时钟回拨 / 手误写入），按最坏情况判定到期。
        # 不做「永久 [OK]」——否则这条坏状态会一直压住提醒。
        return _print_due("状态文件损坏（完成登记时间在未来 %.2f 天）" % (-age_days))
    if age_seconds >= INTERVAL_SECONDS:
        return _print_due("距上次完成登记 %.2f 天（周期 %d 天）"
                          % (age_days, INTERVAL_SECONDS // 86400))
    print("[OK] 微信遗漏回扫未到期（距上次完成登记 %.2f 天，周期 %d 天）"
          % (age_days, INTERVAL_SECONDS // 86400))
    return 0


def cmd_mark_done(_args):
    path = state_file()
    payload = {
        "last_completed_at": now_utc().isoformat(),
        "range_days": RANGE_DAYS,
    }
    tmp_name = None
    try:
        if not path.parent.exists():
            path.parent.mkdir(parents=True, exist_ok=True)
        fd, tmp_name = tempfile.mkstemp(dir=str(path.parent), prefix=".backscan_state.", suffix=".tmp")
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            json.dump(payload, handle, ensure_ascii=False, indent=2)
            handle.write("\n")
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(tmp_name, str(path))
        tmp_name = None
    except OSError as exc:
        print("[FAIL] 回扫完成登记写入失败: %s（%s）" % (path, exc.strerror or exc), file=sys.stderr)
        return 1
    finally:
        if tmp_name:
            try:
                os.unlink(tmp_name)
            except OSError:
                pass
    print("[OK] 已登记微信回扫完成时间: %s" % path)
    print("     last_completed_at=%s range_days=%d" % (payload["last_completed_at"], RANGE_DAYS))
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(description="微信遗漏回扫提醒")
    sub = parser.add_subparsers(dest="command")
    sub.add_parser("status", help="检查是否到期（只读）")
    sub.add_parser("mark-done", help="登记本次回扫完成时间")
    args = parser.parse_args(argv)
    try:
        if args.command == "status":
            return cmd_status(args)
        if args.command == "mark-done":
            return cmd_mark_done(args)
    except Exception as exc:  # 真实错误返回非零，由调用方降级为 [WARN]
        print("[FAIL] 提醒脚本异常: %s" % exc, file=sys.stderr)
        return 1
    parser.print_usage(sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())
