# 发布产物

Release 信息属于 `work/<type>/<id>/release/`，且仅为需要部署的 Work Item 创建。

## `manifest.yaml`

```yaml
version: 1
work_item: <id>
services:
  - service: <name>
    target_branch: <default-branch>
    source_commit: <merged-commit>
    artifact_id: <real-id-or-NOT_CONFIGURED>
    artifact_digest: <sha256:...-or-NOT_CONFIGURED>
    release_order: 1
gates:
  local: NOT_EVALUATED
  daily: NOT_EVALUATED
  staging: NOT_EVALUATED
  production_approval: NOT_EVALUATED
  production_verification: NOT_EVALUATED
```

## `rollout.md`

必需 Schema：

```text
# 发布计划：<work-item-id>

## 范围与制品来源
<目标分支、最终源代码提交、制品 ID、摘要>

## 服务顺序
| Order | Service | Artifact Digest | Dependency | Gate |

## 兼容性与迁移
<API、事件、数据库、配置的兼容性及准确迁移顺序>

## 环境计划
<Daily、Staging、Production 的操作与验证>

## 回滚
<触发条件、制品、服务/数据顺序、负责人和验证方式>

## 生产批准
<人工批准者、时间戳和准确的 Manifest 标识>
```

## `verification.md`

必需 Schema：

```text
# 发布验证：<work-item-id>

| Environment | Service | Deployment/Run ID | Expected Digest | Observed Digest | Status | Timestamp | Evidence |
|---|---|---|---|---|---|---|---|

## 失败与排错
<失败证据、诊断、修复/回滚和重新运行链接>

## 生产验证
<健康、冒烟、指标/错误、业务验证和稳定性证据>
```

每行都使用权威 Gate 状态。缺少真实提供方或 ID 时使用 `NOT_CONFIGURED`/`BLOCKED`，绝不使用 PASS；使用 `NOT_APPLICABLE` 时必须包含理由。
