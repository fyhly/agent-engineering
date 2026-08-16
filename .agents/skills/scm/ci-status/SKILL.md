---
name: ci-status
description: 通过已配置的 SCM 或 CI 提供方，查询并评估某个确切 PR Commit 的 CI 检查。在 CI Loop 中、声称可以 Review、Merge 或发布之前使用。
---

# CI 状态

## 操作

使用操作 `ci-status`。

```text
python3 .agents/skills/infrastructure/external-adapter/scripts/adapter_stub.py ci-status \
  --provider <provider> --repository <repository> --commit <head-commit> \
  --pr-id <pr-id> --ci-run-id <ci-run-id>
```

阅读 `.agents/skills/infrastructure/external-adapter/SKILL.md`，只使用适配器定义的参数。不得查询未指定的 Commit，也不得用本地测试结果替代 CI。

## 必需输入与证据

- 提供方和仓库/服务标识。
- PR ID/URL、源分支和目标分支，以及预期的确切 Head Commit。
- 仓库 Policy 定义的必需检查名称，包括适用的 Lint、Build、Unit、Integration 和 Contract 检查。
- 跟踪已知执行时可选提供的提供方运行/检查 ID。

## 安全前置条件

- 确认 PR 仍指向预期 Commit；来自其他 Commit 的过期检查无效。
- 将缺失、跳过、取消、待定或未知的必需检查视为未通过。
- 返回的命令和证据中不得包含提供方凭据。

## 输出数据与证据

返回汇总状态、提供方、仓库、PR ID/URL、已评估 Commit；并为每项必需检查返回名称、结论、运行/检查 ID、URL、开始/结束时间戳和已脱敏失败证据。

## 门禁与失败处理

- 只有真实提供方针对确切预期 Commit 的每项必需检查均通过时，才返回 `PASS`。
- 必需的真实检查失败时返回 `FAIL`；检查待定/缺失/过期或前置条件不一致时返回 `BLOCKED`；未连接提供方时返回 `NOT_CONFIGURED`。
- CI 失败时进入 Troubleshooting；不得推进到 Merge 或 Release。
- 将 Stub JSON 和退出码作为证据保留。它可以返回 `NOT_CONFIGURED`、`BLOCKED` 或输入校验 `FAIL`；绝不返回 PASS 或真实 CI 证据。
