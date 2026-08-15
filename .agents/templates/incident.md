# 生产事故（Incident）：<标题>

- 编号：`<INC-id>`
- 状态：`DETECTED`
- 严重程度：
- 发现时间：
- 指挥人/负责人：

## 影响

## 时间线

| 时间 | 事件/证据 |
|---|---|

## 当前状态

## 响应产物

- 调查与根因的唯一事实源：`investigation.md`
- 缓解措施与稳定状态的唯一事实源：`mitigation.md`
- 永久修复 Issue 和 Plan：`issues/` 与 `plans/`
- 发布与 Production 验证：`release/`
- 严重 Incident 的复盘正文：`postmortem.md`

不得在此 Incident 主文件中重复上述正文。

## 后续 Work Item

只允许使用 Requirement、Bug、Incident、Tech Debt 或 Maintenance。

## 状态文件

`status.yaml` schema：

```yaml
schema_version: 1
id: <INC-id>
type: incident
status: DETECTED
phase: DETECTION
updated_at: <ISO-8601>
severity: <severity>
impact: <summary>
mitigation_status: NOT_EVALUATED
stability_status: NOT_EVALUATED
issues: {}
gates:
  definition_of_ready: NOT_EVALUATED
  local: NOT_EVALUATED
  daily: NOT_EVALUATED
  staging: NOT_EVALUATED
  production_approval: NOT_EVALUATED
  production_verification: NOT_EVALUATED
  postmortem: NOT_EVALUATED
blockers: []
```
