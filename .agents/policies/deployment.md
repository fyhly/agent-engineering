# 部署策略（Deployment Policy）

```text
PR → CI → Review → Merge → 目标默认分支 Source Commit
→ Build Once → 不可变 Artifact → Daily → Staging → Production
```

Release Manifest 必须绑定服务、目标分支、最终 Source Commit、Artifact ID、Digest 和推进顺序。不得为每个环境独立重新构建。新 Commit 必须产生新 Artifact，并使不再适用的既有验证证据失效。

外部构建、制品仓库或部署 Provider 必须返回真实 ID 和证据。缺少配置时返回 `NOT_CONFIGURED`；失败时返回 `FAIL` / `BLOCKED`，不得伪造 `PASS`。
