# 环境推进工作流（Promotion Workflow）

## 契约

| 字段 | 内容 |
|---|---|
| 输入 | Release Manifest、不可变 Artifact 标识/Digest、发布顺序、真实部署证据和 Gate 状态 |
| 角色 | 开发者（Developer）/测试者（Tester）执行并验证；评审者（Reviewer）检查证据；人工授予生产批准（Production Approval） |
| 策略 | 环境（Environments）、环境门禁（Environment Gates）、部署（Deployment）、回滚（Rollback）、生产安全（Production Safety） |
| 模板 | Release |
| 输出 | 绑定同一 Artifact 的 Daily、Staging 和 Production Gate 证据，以及生产验证结果 |

## 流程

```text
LOCAL → Gate → DAILY → Gate → STAGING → Gate
→ PRODUCTION_APPROVAL → PRODUCTION → 验证 → DONE
```

推进的必须是从已合并的默认分支源 Commit 构建出的精确 Artifact Digest。Daily 需要所有受影响服务和跨服务检查通过；Staging 需要类生产的冒烟测试、E2E、回归、兼容性、迁移、回滚和监控证据。Production 需要绑定 Release Manifest 和 Digest 的人工批准，然后进行健康状态、冒烟、指标/错误、业务及稳定性验证。

不存在 Emergency 捷径。失败时进入 Troubleshooting，然后重新运行受影响的测试/CI 并重新部署当前环境；新的源 Commit 必须产生新 Artifact。

## 门禁（Gate）

每个环境都必须通过明确 Gate。Production 还必须获得绑定精确 Manifest 和 Artifact 的人工批准。

## 失败处理

`FAIL` 时进入 Troubleshooting，并视情回滚。`NOT_CONFIGURED` 或 `BLOCKED` 会停止环境推进；`NOT_APPLICABLE` 必须记录理由。
