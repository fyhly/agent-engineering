# 环境 Gate（Environment Gates）

规范状态只有 `NOT_EVALUATED`、`PASS`、`FAIL`、`BLOCKED`、`NOT_CONFIGURED` 和 `NOT_APPLICABLE`。使用 `NOT_APPLICABLE` 必须记录理由，并在适用时记录批准者或证据。

| Gate | 必需证据 |
|---|---|
| `LOCAL_READY` | 构建、代码检查、单元测试、服务内集成测试、服务启动，以及适用的本地场景测试和迁移验证 |
| `DAILY_READY` | 所有受影响服务均已部署；健康检查、契约测试、跨服务集成测试和 Requirement 场景测试 |
| `STAGING_READY` | 部署、健康检查、冒烟测试、E2E、回归测试、兼容性、数据库迁移、回滚和监控检查 |
| `PRODUCTION_APPROVED` | 与 Manifest、源代码提交、制品摘要、迁移和发布顺序绑定的人工批准 |
| `PRODUCTION_VERIFIED` | 实际制品摘要、健康检查、冒烟测试、指标/错误、业务验证和稳定性观察 |

任何 `FAIL` 都必须进入排错流程。代码发生变更后，必须重新完成受影响的测试和 CI 并生成新制品，之后才能重新验证。`NOT_CONFIGURED` 和 `BLOCKED` 状态不得推进。
