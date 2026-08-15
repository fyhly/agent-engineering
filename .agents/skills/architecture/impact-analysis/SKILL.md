---
name: impact-analysis
description: 确认一个 Work Item 会影响哪些服务与 Contract。在 Requirement、Bug、Incident、Tech Debt 或 Maintenance 拆分 Issue 之前使用；必须用 repos 中的真实代码验证 docs/system 给出的候选服务。默认只读。
---

# 影响分析

## 输入

- Work Item 类型、ID、目标、范围、约束和验收标准。
- 已知证据、服务线索、待解决问题和已接受的决策。

## 前置条件

- 阅读 `AGENTS.md`、架构基线、`.agents/workflows/intake.md` 及适用类型的 Workflow。
- 应用 `.agents/policies/architecture.md`、`service-boundary.md` 和 `decision-making.md`。
- 如果意图尚未明确，或存在必须由用户决定的事项，不得继续推进。

## 步骤

1. 阅读 `docs/system/services.yaml`、`dependencies.yaml`、`environments.yaml`、相关领域文档、架构、设计和 ADR，识别候选服务。
2. 检查 `repos/<service>/` 中的每个候选服务，包括适用的服务指令、入口、API/Event Schema、调用方、消费者、持久化实现和测试。
3. 使用代码证据确认或排除每个候选服务；代码揭示额外生产者、消费者或依赖时，扩大搜索范围。
4. 识别受影响的 Contract、兼容性问题、数据/服务所有权、开发依赖、发布依赖、风险和验证范围。
5. 区分事实缺口与产品或架构决策，并将它们分别交给澄清流程或 `ASK_HUMAN`。

## 结构化输出

返回一个包含以下字段的映射：

```yaml
status: PASS | NEEDS_CLARIFICATION | NEEDS_DECISION | BLOCKED
work_item_id: string
candidate_services: [{service: string, documentation_evidence: [string]}]
confirmed_services: [{service: string, code_evidence: [string], impact: [string]}]
excluded_services: [{service: string, reason: string, evidence: [string]}]
contracts: [{owner: string, consumers: [string], change: string, compatibility: string}]
development_dependencies: [string]
release_dependencies: [string]
risks: [string]
open_questions: [string]
```

## 失败与 ASK_HUMAN

- 无法检查必需的系统知识或仓库时，返回 `BLOCKED`；不得编造证据。
- 意图不明确时使用 `NEEDS_CLARIFICATION`；遇到 `decision-making.md` 定义的情形时使用 `NEEDS_DECISION`。
- 文档与代码的冲突尚未解决，且意味着产品、Contract、所有权或架构变更时，进入 `ASK_HUMAN`。

## 边界

- 保持只读；不得编辑代码、文档、Work Item、分支或外部系统。
- 不得只根据服务名称或 `docs/system/` 确认影响；必须验证 `repos/` 中的代码。
- 不得自行决定 Breaking Change、服务边界变更、公共 Contract 或关键基础设施事项。
- 将已确认的输出交给 `architecture/issue-planning`；不得实施或创建 PR。
