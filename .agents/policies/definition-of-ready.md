# 就绪定义（Definition of Ready）

实施 Issue 只有通过所有适用检查后才能进入 `READY`：

- 目标、范围、非目标和验收标准均清晰明确。
- 已明确最终受影响服务和父 Work Item。
- Issue 拥有独立的 Plan 和测试计划。
- 依赖、Contract 变更、迁移、Rollout、Rollback 和风险均已明确。
- 所需产品和架构决策均已完成。
- 不存在未解决的 Blocker，且 Issue Worktree 的基础引用（base ref）已明确。

不得把不完整的 Issue 假装标记为 `READY` 后开始编写实现代码。
