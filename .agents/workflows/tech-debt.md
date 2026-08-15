# 技术债工作流（Tech Debt Workflow）

## 契约

| 字段 | 内容 |
|---|---|
| 输入 | 当前工程成本/风险、代码证据、目标状态和可度量成果 |
| 角色 | 分析者（Analyst）→ 架构师（Architect）→ 规划者（Planner）→ 开发者（Developer）/ 测试者（Tester）→ 评审者（Reviewer） |
| 策略 | 架构（Architecture）、服务边界（Service Boundary）、兼容性（Compatibility）、测试（Testing）、DoR、DoD |
| 模板 | Tech Debt、Issue、Plan、Decision、ADR、Release |
| 输出 | 已确认范围、Issue/Plan 对、迁移步骤、已度量的改进和验证证据 |

## 流程

1. 描述当前成本、风险、证据和可度量的目标状态。
2. 通过系统知识和代码确认受影响服务。
3. 将工作拆分为带有工程验收标准（Acceptance Criteria）的服务 Issue。
4. 创建覆盖兼容性、渐进迁移、测试和回滚的 Plan。
5. 遵循开发、排错、评审和适用的环境推进工作流。

## 门禁（Gate）

必须使用已声明的工程指标证明改进；仅完成重构不能作为完成证据。

## 失败处理

收益无法度量或架构取舍未解决时阻止规划。实现和验证失败时进入 Troubleshooting；范围扩大时进入 `ASK_HUMAN`。
