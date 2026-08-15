---
name: log-analysis
description: Query and analyze service logs through an external log provider. Use when investigating runtime errors, incidents, deployments, or time-bounded service behavior and real log-platform evidence is required.
---

# Log Analysis

Collect an exact service, environment, time range, and provider-native query.
Do not invent log lines or treat examples as evidence.

Invoke the shared contract validator until a real provider adapter is connected:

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

Treat `NOT_CONFIGURED` as an honest integration gap and `BLOCKED` as missing
query context. A real adapter must return provider query IDs, the exact time
range, and unmodified evidence before a Workflow may use the result.
