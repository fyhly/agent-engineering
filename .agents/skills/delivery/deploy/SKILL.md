---
name: deploy
description: 通过已配置的部署提供方，将不可变发布制品推进到 Daily、Staging 或 Production。仅可按环境顺序使用，并必须采用父 Work Item 的 Release Manifest 中记录的确切 Digest。
---

# 部署

## 操作

针对目标环境 `daily`、`staging` 或 `production` 使用操作 `deploy`。

```text
python3 .agents/skills/infrastructure/external-adapter/scripts/adapter_stub.py deploy \
  --provider <provider> --service <service> --work-item <work-item> \
  --commit <merged-source-commit> \
  --environment <daily|staging|production> --artifact-digest <sha256-digest> \
  --release-manifest <reference> --evidence artifact-recorded=<reference> \
  <required-environment-gate-and-approval-flags>
```

阅读 `.agents/skills/infrastructure/external-adapter/SKILL.md`，只使用适配器定义的参数。Staging 额外提供 `daily-gate` 证据；Production 额外提供 `staging-gate` 证据和 `--approval-id`。部署过程绝不构建制品。

## 必需输入与证据

- Work Item Release Manifest、服务、目标环境、部署目标、发布顺序和提供方引用。
- 目标默认分支的源 Commit，以及来自 `artifact-build` 的制品 ID 和不可变 Digest。
- 必需的前置 Gate 证据：Daily 之前的 Local、Staging 之前的 `DAILY_READY`，以及 Production 之前的 `STAGING_READY`。
- 回滚目标/方案和迁移/兼容性证据。
- 对于 Production，提供绑定到确切 Manifest、源 Commit、Digest、迁移和顺序的 `approval-id` 与 `staging-gate` 证据。

## 安全前置条件

- 确认请求的 Digest 与 Manifest 及每个前序环境完全一致；不得重新构建或替换标签。
- 按 Daily → Staging → Production 顺序推进，不得跳过 Gate。不存在 Emergency 绕过方式。
- 拒绝已过期或不匹配的 Production 批准、不安全的迁移顺序、未知回滚方案，或不完整的受影响服务顺序。
- 对 Secret 和提供方凭据进行脱敏。

## 输出数据与证据

返回状态、提供方、部署/运行 ID 与 URL、服务、环境、目标、源 Commit、请求和观测到的 Digest、发布步骤、时间戳、已脱敏日志/事件；Production 还须返回批准引用。

## 门禁与失败处理

- 真实部署结果可以是 `PASS`、`FAIL` 或 `BLOCKED`；`PASS` 只表示部署完成，并不满足环境验证 Gate。
- 提供方不可访问时返回 `NOT_CONFIGURED`；缺少 Gate、批准、来源、顺序或回滚前置条件时返回 `BLOCKED`。
- 真实操作失败时进入 Troubleshooting 并评估回滚；不得推进到下一环境。
- 将 Stub JSON 和退出码作为证据保留。它可以返回 `NOT_CONFIGURED`、`BLOCKED` 或输入校验 `FAIL`；绝不返回 PASS 或真实部署证据。
