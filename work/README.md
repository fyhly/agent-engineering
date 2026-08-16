# 工作项

`work/` 是研发任务上下文的事实来源。这里只支持五种工作项：需求、缺陷、事故、技术债和维护。

## 归属规则

每个工作项位于 `work/<type>/<work-item-id>/`，聚合原始输入、分析或调查、决策、状态、实施项、计划，以及按需存在的发布信息。实施项、计划和发布信息必须属于具体父工作项；不存在全局 `issues/`、`plans/` 或 `releases/`。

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

一个工作项可以为同一个服务拆出多个独立实施项。开发隔离单元是实施项，并保持一一对应：

```text
实施项 → 计划 → 分支 → 工作树 → 合并请求
```

对应工作树使用 `worktrees/<work-item-id>/<issue-id>-<service>/`，不得退回以服务为唯一隔离单元。

## 维护规则

- 本地工作项保存完整规格和决策上下文；外部跟踪系统如已接入，可作为执行状态来源并记录外部标识。
- 状态只能在对应工作流和门禁满足后推进，不能把代码完成等同于工作项 `DONE`。
- 不涉及部署的工作项不创建空 `release/`；涉及部署时记录默认分支源代码提交、制品摘要、发布顺序和验证证据。
- 事故衍生工作仍映射到这五种类型，不新增其他工作项类型。
- 当前工作区初次实现属于初始化；不创建虚假工作项来假装自动化已经存在。
