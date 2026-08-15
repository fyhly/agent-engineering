# 技术债（Tech Debt）：<标题>

- 编号：`<TECH-id>`
- 状态：`DRAFT`

## 当前问题

## 目标状态

## 分析产物

- 证据、成本、范围/非目标、风险、兼容性、迁移和可度量工程验收标准的唯一事实源：`analysis.md`
- 决策：`decisions.md`

不得在此 Tech Debt 主文件中重复分析正文。

## 状态文件

`status.yaml` schema：

```yaml
schema_version: 1
id: <TECH-id>
type: tech-debt
status: DRAFT
phase: INTAKE
updated_at: <ISO-8601>
issues: {}
measures:
  baseline: <measured-current-state>
  target: <measured-target-state>
  result: NOT_EVALUATED
gates:
  definition_of_ready: NOT_EVALUATED
  local: NOT_EVALUATED
  daily: NOT_EVALUATED
  staging: NOT_EVALUATED
  production_approval: NOT_EVALUATED
  production_verification: NOT_EVALUATED
blockers: []
```
