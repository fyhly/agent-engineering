# Incidents

Incident 用于生产故障或严重异常，必须使用 Incident Workflow：先 Triage 和评估影响，必要时 Mitigation，先恢复并稳定服务，再进行 Root Cause Analysis 和永久修复。

实例可包含 `incident.md`、`investigation.md`、`mitigation.md`、Issues、Plans、Release，以及严重事故的唯一 `postmortem.md` 正文。当前没有 Emergency Release 快捷流程；在明确 Policy 出现前，Incident 仍须遵守既有测试、CI、Review、环境和生产批准 Gate。

后续工作只能按实际性质映射为 Requirement、Bug、Incident、Tech Debt 或 Maintenance。
