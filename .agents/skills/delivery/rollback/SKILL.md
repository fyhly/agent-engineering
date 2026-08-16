---
name: rollback
description: 通过已配置的提供方，将失败或不安全的部署回滚到已识别且此前有效的不可变制品。在满足已批准的回滚触发条件且兼容性允许恢复时使用。
---

# 回滚

## 操作

使用操作 `rollback`。

```text
python3 .agents/skills/infrastructure/external-adapter/scripts/adapter_stub.py rollback \
  --provider <provider> --service <service> \
  --environment <daily|staging|production> --artifact-digest <target-digest> \
  --deployment-id <current-deployment> --release-manifest <reference> \
  --reason <reason> --evidence rollback-plan=<reference> \
  <required-production-authorization-flags>
```

阅读 `.agents/skills/infrastructure/external-adapter/SKILL.md`，只使用适配器定义的参数。Production 还需要 `--approval-id` 和 `rollback-authorized` 证据。复用已知制品；回滚期间绝不重新构建。

## 必需输入与证据

- Work Item 或 Incident、服务、环境、提供方/部署目标、当前部署 ID 和 Digest。
- 此前已验证的目标制品 ID/Digest，以及其源 Commit/来源。
- 已批准的回滚触发条件、负责人/授权、服务顺序和停止条件。
- Contract、依赖、数据库/迁移兼容性分析，以及回滚后验证方案。
- 对于 Production，提供 Production Safety Policy 要求的明确人工授权。

## 安全前置条件

- 确认目标是真实、此前有效且不可变的制品，并与当前数据和依赖服务兼容。
- 回滚不可逆、不安全，或会造成重大产品/数据风险时，停止并进入 `ASK_HUMAN`。
- 遵循依赖和迁移顺序；不存在绕过安全 Gate 的 Emergency 方式。
- 对凭据、Token 和敏感生产数据进行脱敏。

## 输出数据与证据

返回状态、提供方、回滚运行 ID/URL、环境/服务、来源与目标制品 ID 和 Digest、目标源 Commit、授权引用、时间戳、已脱敏日志/事件，以及必需的验证交接信息。

## 门禁与失败处理

- 真实提供方可以返回执行 `PASS`，但只有 `verify` 通过健康检查、冒烟测试、指标/错误和适用业务检查，回滚才算完成。
- 真实回滚失败时返回 `FAIL`，前置条件不安全或不完整时返回 `BLOCKED`，提供方不可访问时返回 `NOT_CONFIGURED`。
- 失败/不安全的回滚仍属于 Incident，需要进入 Troubleshooting 或 `ASK_HUMAN`；未经验证绝不能声称服务已恢复。
- 将 Stub JSON 和退出码作为证据保留。它可以返回 `NOT_CONFIGURED`、`BLOCKED` 或输入校验 `FAIL`；绝不返回 PASS 或真实回滚证据。
