---
name: tracing
description: 通过外部链路追踪提供方获取并分析分布式 Trace。在根据确切 Trace ID 和时间范围诊断跨服务延迟、错误、依赖调用或 Incident 时使用。
---

# 链路追踪

要求提供确切的 Trace ID、服务、环境和时间范围。不得编造 Span，也不得根据文档推断 Trace 查询成功。

在接入真实提供方适配器之前，调用共享 Contract 校验器：

```bash
python3 .agents/skills/infrastructure/external-adapter/scripts/adapter_stub.py \
  trace-query \
  --provider <provider> \
  --service <service> \
  --environment <daily|staging|production> \
  --trace-id <trace-id> \
  --start-time <ISO-8601> \
  --end-time <ISO-8601>
```

将 `NOT_CONFIGURED` 视为集成缺口。真实适配器必须返回提供方查询 ID，以及附带服务和时间元数据的原始 Span 证据。
