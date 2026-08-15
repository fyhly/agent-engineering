---
name: tracing
description: Retrieve and analyze a distributed trace through an external tracing provider. Use when diagnosing cross-service latency, errors, dependency calls, or incidents from an exact trace identifier and time range.
---

# Tracing

Require an exact trace ID, service, environment, and time range. Do not invent
spans or infer a successful trace query from documentation.

Invoke the shared contract validator until a real provider adapter is connected:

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

Treat `NOT_CONFIGURED` as an integration gap. A real adapter must return the
provider query ID and original span evidence with service and timing metadata.
