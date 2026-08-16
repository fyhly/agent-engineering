# 维护工作流（Maintenance Workflow）

## 契约

| 字段 | 内容 |
|---|---|
| 输入 | 维护对象、当前/目标版本或状态、兼容性证据和运维约束 |
| 角色 | 分析者（Analyst）→ 规划者（Planner）→ 开发者（Developer）/ 测试者（Tester）→ 评审者（Reviewer）；存在重大兼容性影响时由架构师（Architect）参与 |
| 策略 | 兼容性（Compatibility）、测试（Testing）、部署（Deployment）、回滚（Rollback）、DoR、DoD |
| 模板 | Maintenance、Issue、Plan、Decision、Release |
| 输出 | Issue/Plan 对、兼容性与迁移证据、实现及适用的发布验证 |

## 流程

1. 识别依赖、运行时、配置或运维对象，以及当前/目标版本。
2. 分析兼容性、安全性、迁移和回滚风险。
3. 创建服务 Issue，并为每个 Issue 创建一份 Plan。
4. 实现并同步编写测试，验证构建、运行时、兼容性和环境行为。
5. 遵循评审、合并、发布和适用的环境推进工作流。

## 门禁（Gate）

Maintenance 不得绕过测试、CI、Review、兼容性检查或环境 Gate。

## 失败处理

兼容性未知或迁移不安全时返回 `BLOCKED/ASK_HUMAN`；执行或验证失败时进入 Troubleshooting。
