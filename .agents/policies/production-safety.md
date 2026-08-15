# 生产安全策略（Production Safety Policy）

- 进入 Production 必须先达到 `STAGING_READY`，并获得明确的人工批准。
- 批准必须绑定准确的 Release Manifest、Source Commit、Artifact Digest、Migration 和 Rollout 顺序；其中任何内容发生变化都会使批准失效。
- Production 部署成功不等于 Work Item 完成：还必须具备 Health、Smoke、Metrics / Error、业务验证和稳定性证据。
- 当前 Policy 未定义 Emergency Release 快捷流程；Incident 必须遵守常规安全 Gate。
- 缺少 Provider、凭证、批准或证据时，必须返回 `NOT_CONFIGURED` 或 `BLOCKED`，绝不能返回 `PASS`。
- 不得在仓库产物或日志中暴露密钥或生产敏感数据。
