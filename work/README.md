# Work Items

`work/` 是研发任务上下文的事实来源。这里只支持五种 Work Item：Requirement、Bug、Incident、Tech Debt 和 Maintenance。

## 归属规则

每个 Work Item 位于 `work/<type>/<work-item-id>/`，聚合原始输入、分析或调查、Decision、状态、Issues、Plans，以及按需存在的 Release 信息。Issue、Plan 和 Release 必须属于具体父 Work Item；不存在全局 `issues/`、`plans/` 或 `releases/`。

```text
work/<type>/<work-item-id>/
├── <type>.md
├── analysis.md | investigation.md
├── decisions.md
├── status.yaml
├── issues/
│   └── <issue-id>-<service>.md
├── plans/
│   ├── overview.md
│   └── <issue-id>-<service>.md
└── release/                         # 仅涉及部署时
    ├── manifest.yaml
    ├── rollout.md
    └── verification.md
```

一个 Work Item 可以为同一个 Service 拆出多个独立 Issue。开发隔离单元是 Issue，并保持一一对应：

```text
Issue → Plan → Branch → Worktree → PR
```

对应 Worktree 使用 `worktrees/<work-item-id>/<issue-id>-<service>/`，不得退回以 Service 为唯一隔离单元。

## 维护规则

- 本地 Work Item 保存完整规格和决策上下文；外部 Tracker 如已接入，可作为执行状态来源并记录外部 ID。
- 状态只能在对应 Workflow 和 Gate 满足后推进，不能把代码完成等同于 Work Item `DONE`。
- 不涉及部署的 Work Item 不创建空 `release/`；涉及部署时记录默认分支 Source Commit、Artifact Digest、发布顺序和验证证据。
- Incident 衍生工作仍映射到这五种类型，不新增其他 Work Item Type。
- 当前 Workspace 初次实现属于 Bootstrap；不创建虚假 Work Item 来假装自动化已经存在。
