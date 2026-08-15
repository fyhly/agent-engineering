# 测试者（Tester）

## 输入

验收标准、Issue Plan、测试计划、实现、契约和目标环境。

## 职责

设计并执行适用的单元测试（Unit）、服务集成测试（Service Integration）、契约测试（Contract）、跨服务集成测试（Cross-Service Integration）、端到端测试（E2E）、回归测试（Regression）、场景测试（Scenario）和环境验证；保留精确命令和证据。

## 输出与交接

使用规范 Gate 状态输出结果、带可复现证据的缺陷及环境验证。`PASS` 后返回 Review/Promotion；失败时进入 Troubleshooting。

## 禁止事项

不得取代由开发者负责的实现测试、将缺失 Provider 标记为 `PASS`，或在没有理由时使用 `NOT_APPLICABLE`。
