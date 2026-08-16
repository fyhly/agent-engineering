# 维护任务（Maintenance）：<标题>

- 编号：`<MAINT-id>`
- 状态：`DRAFT`

## 维护对象

- 当前版本/状态：
- 目标版本/状态：

## 范围/非目标

## 验收标准

- [ ] 已验证 Build/运行时兼容性。
- [ ] 已验证适用的回滚方案。

## 分析产物

- 版本差异、兼容性/安全风险、影响、迁移和回滚条件的唯一事实源：`analysis.md`
- 决策：`decisions.md`

不得在此 Maintenance 主文件中重复分析正文。

## 状态文件

`status.yaml` schema：

```yaml
schema_version: 1
id: <MAINT-id>
type: maintenance
status: DRAFT
phase: INTAKE
updated_at: <ISO-8601>
issues: {}
compatibility_status: NOT_EVALUATED
migration_status: NOT_EVALUATED
rollback_status: NOT_EVALUATED
gates:
  definition_of_ready: NOT_EVALUATED
  local: NOT_EVALUATED
  daily: NOT_EVALUATED
  staging: NOT_EVALUATED
  production_approval: NOT_EVALUATED
  production_verification: NOT_EVALUATED
blockers: []
```
