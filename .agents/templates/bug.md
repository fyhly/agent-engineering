# 缺陷（Bug）：<标题>

- 编号：`<BUG-id>`
- 状态：`DRAFT`
- 环境：
- 严重程度：

## 实际行为

## 预期行为

## 影响

## 调查产物

- 证据、复现、假设、调查、根因和回归测试证明的唯一事实源：`investigation.md`
- 决策：`decisions.md`

不得在此 Bug 主文件中重复调查正文。

## 验收标准

- [ ] 原始失败不再发生。
- [ ] 修复后回归测试通过。

## 状态文件

`status.yaml` schema：

```yaml
schema_version: 1
id: <BUG-id>
type: bug
status: DRAFT
phase: INTAKE
updated_at: <ISO-8601>
issues: {}
debugging:
  reproduction: NOT_EVALUATED
  root_cause: NOT_EVALUATED
  regression_test: NOT_EVALUATED
  attempts: []
gates:
  definition_of_ready: NOT_EVALUATED
  local: NOT_EVALUATED
  daily: NOT_EVALUATED
  staging: NOT_EVALUATED
  production_approval: NOT_EVALUATED
  production_verification: NOT_EVALUATED
blockers: []
```
