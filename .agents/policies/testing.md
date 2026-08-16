# 测试策略（Testing Policy）

| 层级 | 目的 |
|---|---|
| 单元测试（Unit） | 验证小范围代码逻辑 |
| 服务内集成测试（Service Integration） | 验证单个服务内部组件之间的协作 |
| 契约测试（Contract） | 验证 API / Event Schema 和消费者兼容性 |
| 跨服务集成测试（Cross-Service Integration） | 验证多个服务之间的协作 |
| 端到端测试（E2E） | 验证完整的用户 / 业务链路 |
| 回归测试（Regression） | 防止已复现的 Bug / Incident 再次出现 |
| 场景测试（Scenario） | 验证 Requirement 的验收标准 |

Issue Plan 必须明确适用的测试层级和证据。修复 Bug / Incident 时，应证明回归测试在修复前会失败。不得通过删除或跳过失败测试、弱化断言、隐藏错误、吞掉异常或不合理增加超时时间来制造绿色结果。使用 `NOT_APPLICABLE` 时必须记录理由。
