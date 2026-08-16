---
name: issue-planning
description: 将已分析的 Work Item 拆分为可追溯的服务 Issue，并为每个 Issue 编写一份实施 Plan。在 impact-analysis 确认受影响服务后使用，也适用于同一服务需要多个独立 Issue 的情形。
---

# Issue 规划

## 输入

- 已分析的 Work Item 和 `impact-analysis` 输出。
- 验收标准、已确认服务、Contract、依赖、风险和已接受的决策。

## 前置条件

- 阅读 `.agents/workflows/planning.md` 和适用类型的 Workflow。
- 应用 `.agents/policies/architecture.md`、`decision-making.md`、`definition-of-ready.md`、`service-boundary.md` 和 `testing.md`。
- 使用 `.agents/templates/issue.md` 和 `.agents/templates/plan.md`。
- 影响分析状态不是 `PASS` 或仍有阻断性决策未解决时停止。

## 步骤

1. 将 Work Item 拆分为小型、独立、可测试、可审查的服务 Issue；当多个范围可以独立开发和审查时，为同一服务创建多个 Issue。
2. 使用既定追溯字段，为每个 Issue 分配且仅分配一个 Plan、Branch、Worktree 路径和 PR 占位符。
3. 分别维护开发依赖图和发布依赖图；记录哪些 Issue 可以并行推进。
4. 编写总体 Plan 和每个 Issue 的决策完备 Plan，覆盖方案、受影响模块、API/Event/DB 变更、错误处理、测试、迁移、兼容性、发布推进、回滚、风险、ADR 和 DoD。
5. 按 Definition of Ready 评估每个 Issue；未完成的 Issue 不得标记为 READY，并须列出确切阻断项。

## 结构化输出

返回一个包含以下字段的映射：

```yaml
status: READY | NEEDS_CLARIFICATION | NEEDS_DECISION | BLOCKED
work_item_id: string
overview_plan: string
issues:
  - {id: string, service: string, issue_path: string, plan_path: string,
     branch: string, worktree: string, pr: string, status: string}
development_dependencies: [{from: string, to: string, reason: string}]
release_dependencies: [{from: string, to: string, reason: string}]
parallel_groups: [[string]]
dor_failures: [{issue: string, checks: [string]}]
```

## 失败与 ASK_HUMAN

- 已确认影响、必需证据或父 Work Item 位置不可用时，返回 `BLOCKED`。
- 产品行为含糊、范围扩大、Breaking Change、重大 Contract、所有权、架构或依赖选择未解决时，使用澄清流程或 `ASK_HUMAN`。
- 不得仅因为可以开始实施就将 Issue 标记为 READY。

## 边界

- 只在获授权的父 Work Item 下编写 Issue 与 Plan 规格。
- 不得把 Requirement 当作超级 Issue，也不得将同一服务的多个 Issue 合并到共享 Branch、Worktree 或 PR。
- 不得创建分支、Worktree、Commit、外部 Issue 或 PR，也不得实施代码。
- 不得新增 Work Item 类型、顶层目录、平台、模板或脚本。
