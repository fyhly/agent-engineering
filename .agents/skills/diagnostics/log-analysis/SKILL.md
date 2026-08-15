---
name: log-analysis
description: 通过外部日志提供方查询并分析服务日志。在调查运行时错误、Incident、部署或限定时间范围的服务行为，且需要真实日志平台证据时使用。
---

# 日志分析

收集确切的服务、环境、时间范围和提供方原生查询。不得编造日志行，也不得将示例视为证据。

在接入真实提供方适配器之前，调用共享 Contract 校验器：

```bash
python3 .agents/skills/infrastructure/external-adapter/scripts/adapter_stub.py \
  log-query \
  --provider <provider> \
  --service <service> \
  --environment <daily|staging|production> \
  --query <provider-query> \
  --start-time <ISO-8601> \
  --end-time <ISO-8601>
```

将 `NOT_CONFIGURED` 视为如实报告的集成缺口，将 `BLOCKED` 视为缺少查询上下文。真实适配器必须返回提供方查询 ID、确切时间范围和未经修改的证据，Workflow 才可使用该结果。
