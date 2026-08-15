---
name: metrics
description: 通过外部指标提供方查询服务指标。用于需要真实时序证据的健康检查、性能分析、Incident 调查、推进 Gate 或生产验证。
---

# 指标查询

收集确切的服务、环境、时间范围和提供方原生查询。不得合成样本、图表、阈值或健康检查成功证据。

在接入真实提供方适配器之前，调用共享 Contract 校验器：

```bash
python3 .agents/skills/infrastructure/external-adapter/scripts/adapter_stub.py \
  metrics-query \
  --provider <provider> \
  --service <service> \
  --environment <daily|staging|production> \
  --query <provider-query> \
  --start-time <ISO-8601> \
  --end-time <ISO-8601>
```

将 `NOT_CONFIGURED` 视为集成缺口。真实适配器必须把提供方查询、时间范围、序列标签和查询标识符作为证据保留。
