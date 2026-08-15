# 发布工作流（Release Workflow）

## 契约

| 字段 | 内容 |
|---|---|
| 输入 | 已合并到目标默认分支的源 Commit、已通过的 CI/Review、发布依赖和 Provider 配置 |
| 角色 | 开发者（Developer）/测试者（Tester）负责准备和验证；评审者（Reviewer）检查来源和 Gate；人工批准 Production |
| 策略 | 部署（Deployment）、兼容性（Compatibility）、回滚（Rollback）、生产安全（Production Safety）、环境门禁（Environment Gates） |
| 模板 | Release（`manifest.yaml`、`rollout.md`、`verification.md`） |
| 输出 | 每个已合并源 Commit 对应的一个不可变 Artifact、Release Manifest、发布/回滚计划和环境证据 |

## 流程

1. 确认每个发布 Issue 的 PR、CI、Review 和 Merge 状态。
2. 从每个服务目标默认分支上的最终源 Commit 仅构建一次。
3. 在 `release/manifest.yaml` 和 `rollout.md` 中记录服务、目标分支、源 Commit、Artifact ID、Digest、顺序、迁移、兼容性和回滚信息。
4. 将同一 Digest 依次推进到 Daily、Staging 和 Production。
5. 在 `verification.md` 中记录真实的部署和验证证据。

## 门禁（Gate）

按环境重新构建、来源未知、Digest 不同、缺少人工 Production Approval 或外部系统未配置，都会阻止 Release。不涉及部署的 Work Item 可将 Release 标记为 `NOT_APPLICABLE`，但必须记录理由。

## 失败处理

构建、部署或验证失败时进入 Troubleshooting。来源不匹配或缺少 Provider 时返回 `BLOCKED/NOT_CONFIGURED`；新的源 Commit 需要重新执行 Build Once 及受影响的 Gate。
