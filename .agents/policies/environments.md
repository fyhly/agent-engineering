# 环境策略（Environments Policy）

唯一允许的环境推进顺序是 `Local → Daily → Staging → Production`。

- Local：开发、构建、代码检查、单元测试、服务内集成测试、服务启动、本地场景测试和适用的迁移验证。
- Daily：覆盖所有受影响服务，执行健康检查、契约测试、跨服务集成测试和 Requirement 场景验证。
- Staging：执行接近生产环境的部署、健康检查、冒烟测试、E2E、回归、兼容性、迁移、回滚和监控验证。
- Production：需要人工批准，并验证精确的制品摘要、健康检查、冒烟测试、指标/错误、业务行为和稳定性观察。

未连接的环境必须标记为 `NOT_CONFIGURED`，不能标记为 `PASS`。环境推进必须通过 `environment-gates.md` 定义的明确 Gate；Incident 不存在快捷通道。
