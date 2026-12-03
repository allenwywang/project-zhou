# 公众号个人站主同步与微信回扫 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 让个人站同步在必要时提醒进行 30 天一次的微信遗漏回扫，而不自动触发 hosts 抓包。

**Architecture:** 新增一个标准库 Python CLI 管理回扫状态和提醒，由现有 zlsdcg shell 包装器调用。文档将个人站设为默认公众号入口，微信保留为独立兜底管线。

**Tech Stack:** Python 3.9 标准库、Bash、Markdown。

**Spec:** `docs/superpowers/specs/2026-11-23-wechat-backscan-design.md`

## Global Constraints

- 提醒不得自动修改 hosts、启动微信或执行抓包。
- 回扫周期 30 天，回扫范围 35 天，只读状态失败不得阻断个人站同步。
- 不引入依赖，不创建测试框架文件，不执行 git commit。

## Review Focus

- 无状态与损坏状态必须提醒：临时状态 CLI 测试覆盖。
- 边界恰好 30 天必须提醒：临时状态 CLI 测试覆盖。
- `mark-done` 必须持久化且随后不提醒：临时状态 CLI 测试覆盖。
- 无新增文章时也不能跳过提醒：提醒调用放在 `publish` 的零新增早退之前，并用 shell 静态检查验证。

---

### Task 1: 回扫状态与提醒

**Files:**
- Create: `scripts/wechat_backscan_reminder.py`
- Modify: `.claude/skills/doc-ingest/scripts/run_zlsdcg_sync.sh`

**Interfaces:**
- `status`：输出 `[DUE]` 或 `[OK]`，到期时给出回扫和完成登记命令。
- `mark-done`：原子写入 `data/wechat_archive/backscan_state.json`。
- `WECHAT_BACKSCAN_STATE_FILE`：仅供隔离验证覆盖状态路径。

- [ ] **Step 1: 实现标准库 CLI**：使用带时区当前时间；无记录、损坏或年龄 `>= 30 * 86400` 秒为到期；登记包含 `last_completed_at` 和 `range_days: 35`。
- [ ] **Step 2: 接入包装器**：在 `prepare` 与 `publish` 分支开头调用 `status`，调用失败仅输出 `[WARN]`，不得 `exit`。
- [ ] **Step 3: 隔离验证五种状态**：通过临时文件依次验证无记录、29 天、30 天、损坏 JSON、`mark-done` 后的输出和退出行为。

### Task 2: 流程文档同步

**Files:**
- Modify: `.claude/skills/doc-ingest/SKILL.md`
- Modify: `AGENTS.md`
- Modify: `.claude/skills/doc-ingest/references/variables.md`

**Interfaces:**
- 日常公众号归档入口固定为 `run_zlsdcg_sync.sh prepare|publish`。
- 微信回扫固定使用 `wechat_client_fetch.py fetch --since-days 35`，完成后执行 `wechat_backscan_reminder.py mark-done`。

- [ ] **Step 1: 更新通道决策树和增量命令**：个人站为主；微信为 30 天提醒的独立回扫，不再把抓包列为日常步骤。
- [ ] **Step 2: 更新项目规范**：§2、§5.6/§5.7 和版本速览保持一致，并用 `wc -c AGENTS.md` 核对体量。
- [ ] **Step 3: 最终验证**：运行 `bash -n`、Python 编译与临时状态端到端命令；检查 `git status --short`，只保留本任务文件。
