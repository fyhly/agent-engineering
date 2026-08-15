# Issue Worktrees

`worktrees/` 是 Work Item 的实际开发区。隔离单元是 Issue，不是 Service：

```text
worktrees/<work-item-id>/<issue-id>-<service>/
```

同一 Work Item、同一 Service 可以有多个独立 Worktree，例如：

```text
worktrees/<work-item-id>/<issue-a>-<service>/
worktrees/<work-item-id>/<issue-b>-<service>/
```

每个 Issue 必须保持 `Issue → Plan → Branch → Worktree → PR` 一一对应。Worktree 从 `repos/<service>/` 的明确基准 Commit 创建，拥有独立 Branch；并行 Agent 不得共享同一个可写 Working Tree，也不得直接回写基准目录。

Worktree 只承载当前开发修改，不是 Work Item 上下文或长期知识的事实来源。清理前必须确认相关变更已经安全提交、推送或合并；不得对不明确目标执行破坏性清理。
