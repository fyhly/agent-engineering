# 受理工作流（Intake Workflow）

## 契约

| 字段 | 内容 |
|---|---|
| 输入 | 用户请求或观测到的工程事件、紧迫程度和可用证据 |
| 角色 | 分析者（Analyst）；仅涉及文档时由文档维护者（Documenter）处理 |
| 策略 | 架构（Architecture）、决策（Decision-Making）、文档（Documentation） |
| 模板 | Requirement、Bug、Incident、Tech Debt 或 Maintenance |
| 输出 | 已分类的意图、保留的原始输入、责任人、初始上下文和未解问题 |

## 流程

1. 将任务分类为 Requirement、Bug、Incident、Tech Debt 或 Maintenance；不允许第六种 Work Item 类型。
2. 保留原始输入，并识别目标（Goal）、范围（Scope）、紧迫程度和已知证据。
3. 将仅涉及文档的意图路由到 `documentation.md`。
4. 意图不明时使用 `NEEDS_CLARIFICATION`；决策权属于用户时使用 `NEEDS_DECISION`。
5. 创建对应类型的 Work Item 上下文，再交接给对应 Workflow。

## 门禁（Gate）

类型和责任人必须明确；否则任务必须携带决策请求被明确阻塞。初始 Workspace Bootstrap 是在机制可用前不创建 Work Item 的唯一例外。

## 失败处理

意图未知时进入 `NEEDS_CLARIFICATION`；超出 Agent 权限的选择进入 `NEEDS_DECISION/ASK_HUMAN`。不得创建推测性 Work Item 或第六种类型。
