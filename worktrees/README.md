# 实施项工作树

`worktrees/` 是工作项的实际开发区。隔离单元是实施项，而不是服务：

```text
worktrees/<work-item-id>/<issue-id>-<service>/
```

同一工作项、同一服务可以有多个独立工作树，例如：

```text
worktrees/<work-item-id>/<issue-a>-<service>/
worktrees/<work-item-id>/<issue-b>-<service>/
```

每个实施项必须保持 `实施项 → 计划 → 分支 → 工作树 → 合并请求` 一一对应。工作树从 `repos/<service>/` 的明确基准提交创建，并拥有独立分支；并行智能体不得共享同一个可写工作树，也不得直接回写基准目录。

工作树只承载当前开发修改，不是工作项上下文或长期知识的事实来源。清理前必须确认相关变更已经安全提交、推送或合并；不得对不明确目标执行破坏性清理。
