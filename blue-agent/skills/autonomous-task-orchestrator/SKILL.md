---
name: autonomous-task-orchestrator
description: Governs background task execution, native Antigravity task/subagent orchestration, 15-20 minute timeout enforcement, GitHub/Notion sync, and Task Debt rollover aligned with Abdo's daily blocks.
---

# Autonomous Task Orchestrator & Lifecycle Engine (v2.0)

This skill bridges Antigravity runtime orchestration tools (`run_command`, `manage_task`, `schedule`, `invoke_subagent`, `manage_subagents`, `update_steps`) with external trackers (GitHub MCP, Notion MCP) and workspace Task Debt discipline.

---

## 1. Execution & Subagent Primitives Contract

1. **Bounded Non-Interactive Commands**:
   - Always pass non-interactive flags (`-y`, `--non-interactive`, `-Force`) so background processes never hang on stdin prompts.
   - Set `WaitMsBeforeAsync` between `500` and `10000` ms depending on expected runtime, and always set `NotificationTimeoutSeconds` on finite background tasks.
2. **Native Lifecycle & Scheduling**:
   - Inspect or terminate live background shell tasks using `manage_task` (`list`, `status`, `send_input`, `kill`).
   - Inspect or stop delegated subagents using `manage_subagents` (`list`, `kill`, `kill_all`).
   - Never use shell `sleep` loops as timers; use `schedule` (`DurationSeconds` or `CronExpression`).

---

## 2. 15-20 Minute Hard Cap Enforcement

- **15-Minute Checkpoint**: If debugging or a long-running task shows no forward progress at 15 minutes, pause, isolate variables, and inspect raw logs.
- **20-Minute Cutoff**: Terminate stalled tasks via `manage_task` (`kill`) and deliver the root-cause architectural fix instead of continuing prompt loops.
- **Stale Log Auditor**: Audit orphaned session logs under `C:\Users\A5\.gemini\antigravity\brain` with:
  ```powershell
  powershell -ExecutionPolicy Bypass -File blue-agent/scripts/manage_task_lifecycle.ps1 -MaxAgeMinutes 20
  ```

---

## 3. External Sync (GitHub & Notion MCP)

- **GitHub MCP (`https://api.githubcopilot.com/mcp/`)**: Sync issues, PR checks, and convert overdue Task Debt items into tracked GitHub issues when requested.
- **Notion MCP (`blue-agent/plugins/notion/`)**: Sync verified daily progress and `Flora_Home` base camp tables (`NOTION_TOKEN` loaded from `.env`).
- **DAG Visualization**: Generate multi-agent execution graphs via:
  ```bash
  node blue-agent/scripts/generate_subagent_dag.js
  ```

---

## 4. Task Debt Discipline

- Follow [references/TASK_DEBT_PROTOCOL.md](references/TASK_DEBT_PROTOCOL.md) strictly.
- Incomplete tasks NEVER vanish; log them with their root bottleneck in `PROGRESS_TRACKER.md` and clear them before discretionary exploration in the next matching block.
