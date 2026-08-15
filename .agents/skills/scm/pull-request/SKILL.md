---
name: pull-request
description: 通过已配置的 SCM 提供方，为一个 Work Item Issue 创建服务 PR。在本地验证完成、Branch 需要进入 PR、CI、Review 和 Merge 流程时使用。
---

# Pull Request 管理

## 操作

使用操作 `pr-create`。

阅读 `.agents/skills/infrastructure/external-adapter/SKILL.md`，然后调用当前可执行 Stub：

```text
python3 .agents/skills/infrastructure/external-adapter/scripts/adapter_stub.py pr-create \
  --provider <provider> --repository <repository> \
  --work-item <work-item> --issue <issue> \
  --head <source-branch> --base <target-default-branch> --commit <head-commit> \
  --evidence local-gate=<reference> --evidence self-review=<reference>
```

只使用适配器定义的参数。不得编造提供方参数或绕过适配器。

## 必需输入与证据

- 仓库/服务标识和已配置 SCM 提供方引用。
- Work Item ID、Issue ID、Issue Worktree，以及一一对应的 Plan/Branch 关系。
- 源 Branch、目标默认 Branch、确切 Head Commit、标题和正文。
- 绑定到 Head Commit 的 Local Gate，以及适用的 Build/Lint/Test 证据。
- 名为 `local-gate` 和 `self-review` 的证据引用。

## 安全前置条件

- 确认开发发生在 `worktrees/<work-item>/<issue>-<service>/`，而不是 `repos/` 或默认 Branch。
- 确认 PR 同时关联 Work Item 和 Issue，并以已登记默认 Branch 为目标。
- 拒绝脏、含糊、缺失或不匹配的 Head Commit。绝不 Force Push 共享默认 Branch。
- 对命令、Payload 和证据中的凭据与 Token 进行脱敏。

## 输出数据与证据

返回状态、操作/动作、提供方、仓库、PR ID/URL/状态、源和目标 Branch、确切 Head Commit、关联 Work Item/Issue、时间戳、适配器退出码和已脱敏提供方证据。

## 门禁与失败处理

- 只有已配置的真实提供方以 ID/URL 和匹配 Commit 确认请求的 PR 状态时，才返回 `PASS`。
- 提供方或凭据不可用时返回 `NOT_CONFIGURED`；前置条件缺失或不一致时返回 `BLOCKED`。
- 真实提供方拒绝操作时返回 `FAIL`。不得根据本地 Branch、已准备正文、Mock 或 Stub 调用推断成功。
- 将 Stub JSON 和退出码作为证据保留。未配置提供方时返回 `NOT_CONFIGURED`，缺少前置条件时返回 `BLOCKED`，输入无效时返回 `FAIL`；绝不返回 PASS。
