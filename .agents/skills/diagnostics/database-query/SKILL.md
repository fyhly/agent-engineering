---
name: database-query
description: Execute an explicitly authorized read-only diagnostic database query through an external provider. Use when troubleshooting requires real database evidence and the database, environment, query, and read-only authorization are known.
---

# Database Query

Use this Skill only for diagnostic read-only queries. Never place credentials in
arguments or evidence, and never represent a fixture as a real database result.

Invoke the shared contract validator until a real provider adapter is connected:

```bash
python3 .agents/skills/infrastructure/external-adapter/scripts/adapter_stub.py \
  db-query \
  --provider <provider> \
  --service <service> \
  --environment <daily|staging|production> \
  --database <database-id> \
  --query <read-only-query> \
  --evidence read-only-query=<authorization-reference>
```

Missing read-only authorization is `BLOCKED`. A complete request remains
`NOT_CONFIGURED` until a real database adapter is connected. Any future adapter
must separately enforce read-only execution and return a provider query ID.
