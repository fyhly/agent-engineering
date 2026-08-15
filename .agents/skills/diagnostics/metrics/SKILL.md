---
name: metrics
description: Query service metrics through an external metrics provider. Use for health checks, performance analysis, incident investigation, promotion gates, or production verification that requires real time-series evidence.
---

# Metrics

Collect an exact service, environment, time range, and provider-native query.
Do not synthesize samples, charts, thresholds, or successful health evidence.

Invoke the shared contract validator until a real provider adapter is connected:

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

Treat `NOT_CONFIGURED` as an integration gap. A real adapter must preserve the
provider query, time range, series labels, and query identifier as evidence.
