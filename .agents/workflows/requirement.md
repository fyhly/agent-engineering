# 需求工作流（Requirement Workflow）

## 契约

| 字段 | 内容 |
|---|---|
| 输入 | Requirement 输入、验收标准（Acceptance Criteria）、系统知识、仓库基准和已有决策 |
| 角色 | 分析者（Analyst）→ 架构师（Architect）→ 规划者（Planner）→ 开发者（Developer）/ 测试者（Tester）→ 评审者（Reviewer）；需要时由文档维护者（Documenter）参与 |
| 策略 | 架构（Architecture）、决策（Decision-Making）、服务边界（Service Boundary）、兼容性（Compatibility）、DoR、DoD |
| 模板 | Requirement、Issue、Plan、Decision、ADR、Release |
| 输出 | 已确认的影响范围、总体 Plan、Issue/Plan 对、依赖图、交付和验证证据 |

## 流程

1. 将目标（Goal）、范围（Scope）、非目标（Non-goals）、约束（Constraints）和验收标准结构化。
2. 读取 `docs/system/`、相关架构/设计/ADR，再检查 `repos/` 以确认受影响服务。
3. 解决澄清（Clarification）和决策（Decision）事项；仅在对应政策适用时使用 RFC/ADR。
4. 将 Requirement 拆分为小而独立、可测试、可审查的服务 Issue。同一服务可有多个 Issue。
5. 创建 `plans/overview.md` 和每个 Issue 对应的 Plan，其中包含测试 Plan、依赖、兼容性、发布和回滚。
6. 进入开发（Development）前强制满足就绪定义（Definition of Ready）。
7. 通过 Review、Release、环境推进、生产验证和完成定义（Definition of Done）汇总所有 Issue 结果。

## 门禁（Gate）

只有满足 Definition of Ready 后才能开始开发。完成时，每个 Issue 及其父 Requirement 都必须满足适用的 Definition of Done 和环境 Gate。

## 失败处理

分析不确定时返回澄清/决策（Clarification/Decision）；实现或验证失败时进入 Troubleshooting。
