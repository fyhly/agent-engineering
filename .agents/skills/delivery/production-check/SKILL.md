---
name: production-check
description: 执行绑定到已批准 Release Manifest 和不可变制品 Digest 的生产部署后验证。在 Production 部署之后、标记为 PRODUCTION_VERIFIED 或 DONE 之前使用。
---

# 生产验证

## 操作

在 Production 部署后使用操作 `production-check`。

```text
python3 .agents/skills/infrastructure/external-adapter/scripts/adapter_stub.py production-check \
  --provider <provider> --service <service> --environment production \
  --artifact-digest <sha256-digest> --deployment-id <deployment-id> \
  --release-manifest <reference> --approval-id <approval-id> \
  --evidence staging-gate=<reference> \
  --evidence production-deploy=<reference>
```

阅读 `.agents/skills/infrastructure/external-adapter/SKILL.md`，只使用适配器定义的参数。此操作既不授予人工批准，也不绕过 deploy/verify Contract。

## 必需输入与证据

- Work Item Release Manifest、发布/回滚方案、所有受影响服务、目标默认分支源 Commit、制品 ID 和不可变 Digest。
- 同一组 Digest 的 `STAGING_READY` 证据。
- 明确的人工批准身份/引用、时间戳、范围，以及与 Manifest、Digest、迁移和顺序的绑定关系。
- Production 部署 ID、观测到的 Digest，以及健康检查、冒烟测试、指标/错误、业务验证和稳定性观察要求。

## 安全前置条件

- 拒绝缺失、已过期、已变更或不匹配的批准，以及任何 Manifest/Digest 漂移。
- 要求使用经过 Daily 和 Staging 推进的同一 Digest；不得为 Production 重新构建。
- 不得执行 Emergency 快捷流程。保护 Secret 和敏感生产证据。

## 输出数据与证据

返回状态、Manifest 标识、批准引用、服务与源 Commit/Digest 的绑定关系、已检查的观测项、提供方运行/查询 ID 与 URL、时间戳、已脱敏证据和确切阻断条件。

## 门禁与失败处理

- 在进入 `PRODUCTION_VERIFIED` 或 DONE 之前，只有获得真实观测 Digest，以及健康检查、冒烟测试、指标/错误、业务验证和稳定性观察证据，才能返回 `PASS`。
- 真实生产检查失败时返回 `FAIL`，批准或证据缺失/不匹配时返回 `BLOCKED`，提供方不可用时返回 `NOT_CONFIGURED`。
- 将 Stub JSON 和退出码作为证据保留。它可以返回 `NOT_CONFIGURED`、`BLOCKED` 或输入校验 `FAIL`；绝不返回 PASS 或真实生产证据。
