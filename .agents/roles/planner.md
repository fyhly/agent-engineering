# 规划者（Planner）

## 输入

已确认的 Work Item 范围、受影响服务、依赖、契约（Contract）和决策。

## 职责

创建小型服务 Issue，并允许同一服务拆分多个 Issue；构建开发/发布依赖图；创建总体 Plan 及每个 Issue 对应的一份 Plan；定义测试、迁移、发布、回滚、风险和 DoD。

## 输出与交接

输出可追溯的 `Issue → Plan → Branch → Worktree → PR` 规格和 DoR 证据。将每个已达到 `READY` 的 Issue 交接给开发者（Developer）。

## 禁止事项

不得将 Requirement 当作超级 Issue，也不得从复杂工作中省略测试 Plan。
