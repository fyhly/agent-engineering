---
name: artifact-build
description: 在 PR、CI、Review 和 Merge 完成后，根据进入服务目标默认分支的最终源 Commit 构建或解析一个不可变、可部署的制品。仅在推进 Daily 之前执行一次。
---

# 制品构建

## 操作

使用操作 `artifact-build`。

```text
python3 .agents/skills/infrastructure/external-adapter/scripts/adapter_stub.py artifact-build \
  --provider <provider> --repository <repository> --service <service> \
  --default-branch <target-default-branch> --commit <merged-source-commit> \
  --evidence merged=<reference> --evidence ci-pass=<reference> \
  --evidence review-pass=<reference>
```

阅读 `.agents/skills/infrastructure/external-adapter/SKILL.md`，只使用适配器定义的参数。对于同一个源 Commit，应优先解析已有的不可变制品，而不是重新构建。

## 必需输入与证据

- Work Item、Issue、服务、仓库、目标默认分支，以及 Merge 后的确切源 Commit。
- PR ID/URL，以及名为 `merged`、`ci-pass` 和 `review-pass` 的证据引用；它们必须都绑定到该 Commit。
- 构建定义/提供方引用，以及预期制品坐标。
- Release Manifest 目标及适用的源码/构建元数据。

## 安全前置条件

- 验证源 Commit 已实际进入登记的目标默认分支；绝不能把 PR Head 构建为可推进的发布制品。
- 针对该源 Commit 只构建一次，并保留不可变来源信息。不得分别为 Daily、Staging 或 Production 重新构建。
- 拒绝脏源码状态、缺少 Digest 的可变标签、Commit 证据不匹配，或缺少 CI/Review/Merge 证据的请求。
- 不得暴露镜像仓库凭据或 Secret。

## 输出数据与证据

返回状态、提供方、服务、目标分支、源 Commit、构建 ID、制品 ID/URI、不可变 Digest、构建定义、时间戳、来源/证明、已脱敏日志，以及是否复用了已有制品。

## 门禁与失败处理

- 只有真实构建器/制品仓库提供了可追溯到确切 Merge 源 Commit 的不可变制品和 Digest 时，才返回 `PASS`。
- 真实构建失败时返回 `FAIL`，来源或前置条件不匹配时返回 `BLOCKED`，构建器/制品仓库未配置时返回 `NOT_CONFIGURED`。
- 新的源 Commit 必须重新构建，并使受影响的下游证据失效；环境推进必须保持相同 Digest。
- 将 Stub JSON 和退出码作为证据保留。它可以返回 `NOT_CONFIGURED`、`BLOCKED` 或输入校验 `FAIL`；绝不返回 PASS 或真实制品/Digest。
