# 需求（Requirement）：<标题>

- 编号：`<REQ-id>`
- 状态：`DRAFT`
- 提出人：
- 创建时间：

## 原始输入

<原文或输入链接>

## 分析产物

- 目标、范围、非目标、约束、验收标准、影响、依赖、风险和待解决问题的唯一事实源：`analysis.md`
- 决策：`decisions.md`

不得在此 Requirement 主文件中重复分析正文。

## 状态文件

`status.yaml` schema：

```yaml
schema_version: 1
id: <REQ-id>
type: requirement
status: DRAFT
phase: INTAKE
updated_at: <ISO-8601>
issues: {}
gates:
  definition_of_ready: NOT_EVALUATED
  local: NOT_EVALUATED
  daily: NOT_EVALUATED
  staging: NOT_EVALUATED
  production_approval: NOT_EVALUATED
  production_verification: NOT_EVALUATED
blockers: []
```

只使用适用 Workflow 和 Policy 允许的状态。使用 `NOT_APPLICABLE` 时，必须在 `blockers` 或关联证据中说明理由。
