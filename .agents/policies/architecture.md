# 架构策略（Architecture Policy）

## 不可变约束

- 核心顶层区域只能是 `.agents/`、`docs/`、`work/`、`repos/` 和 `worktrees/`。
- 不得创建顶层 `contracts/`、`scripts/`、`config/`、`releases/`、`system/`、`adr/` 或 `.agents/contracts/`。
- 不得新增独立 Agent 平台、守护进程、控制平面、数据库、调度器或 Web UI。
- 系统知识属于 `docs/system/`；工作区或跨服务 ADR 属于 `docs/adr/`；Issue、Plan 和 Release 属于具体 Work Item。
- 服务实现事实位于 `repos/<service>/`；可写改动位于 Issue Worktree。

架构变更必须有证据，并遵循适用的 Decision / RFC / ADR 流程。无法消解的基线冲突必须进入 `ASK_HUMAN`。首次 Bootstrap 仅限 Workspace 机制建设，但仍必须完成测试、Review、真实性检查和架构一致性审查。
