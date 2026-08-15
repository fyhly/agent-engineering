# 规划工作流（Planning Workflow）

## 契约

| 字段 | 内容 |
|---|---|
| 输入 | 已分析的 Work Item、已确认服务、决策、依赖和验收标准（Acceptance Criteria） |
| 角色 | 规划者（Planner）；架构师（Architect）审查跨服务/契约（Contract）选择；测试者（Tester）审查测试 Plan |
| 策略 | 架构（Architecture）、服务边界（Service Boundary）、兼容性（Compatibility）、测试（Testing）、决策（Decision-Making）、DoR |
| 模板 | Issue、Plan、Decision、ADR |
| 输出 | 总体 Plan、依赖图，以及每个开发单元对应的一组独立 Issue/Plan |

## 流程

1. 创建小而独立、可测试、可审查的服务 Issue；允许一个服务对应多个 Issue。
2. 分别维护开发依赖图和发布依赖图。
3. 创建一份总体 Plan，并为每个 Issue 创建且仅创建一份实施 Plan。
4. 每份 Plan 都定义方案、受影响模块、API/Event/DB 变更、错误处理、测试 Plan、迁移、回滚、风险和 DoD。
5. 建立可追溯链 `Issue → Plan → Branch → Worktree → PR`。

## 门禁（Gate）

所有就绪定义（Definition of Ready）检查都必须通过，且每个实施 Issue 都必须有自己的 Plan 和依赖状态。

## 失败处理

缺少产品意图时返回澄清（Clarification）；涉及重大架构/契约选择时进入 `ASK_HUMAN`；证据不完整时 Issue 不得进入 `READY`。
