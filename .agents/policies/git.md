# Git 策略（Git Policy）

## Repository 模型

- `repos/<service>/` 是独立 Git 克隆和干净的基准视图，绝不是子模块或外层工作区 gitlink。
- 开发 Work Item 时绝不直接修改 `repos/`。
- 一个 Issue 独占一个 Plan、Branch、Worktree 和 PR。同一 Work Item / Service 可以有多个独立 Issue。
- Worktree 路径固定为 `worktrees/<work-item-id>/<issue-id>-<service>/`。

## Branch 与历史

根据 Work Item 类型使用 `feature/`、`fix/`、`hotfix/`、`refactor/` 或 `chore/`，后接 Work Item ID、Issue ID 和 Service。使用 Conventional Commits；每个 Commit 应保持逻辑完整；PR 必须同时关联 Work Item ID 和 Issue ID；不得强制推送共享默认分支；修复公共历史时优先使用 Revert。

Merge 前必须通过 CI 和独立 Review。必须记录实际进入目标默认分支的最终 Source Commit。
