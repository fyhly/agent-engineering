---
name: rollback
description: Roll back a failed or unsafe deployment to an identified previously valid immutable Artifact through the configured provider. Use when the approved rollback trigger is met and compatibility permits recovery.
---

# Rollback

## Operation

Use operation `rollback`.

```text
python3 .agents/skills/infrastructure/external-adapter/scripts/adapter_stub.py rollback \
  --provider <provider> --service <service> \
  --environment <daily|staging|production> --artifact-digest <target-digest> \
  --deployment-id <current-deployment> --release-manifest <reference> \
  --reason <reason> --evidence rollback-plan=<reference> \
  <required-production-authorization-flags>
```

Read `.agents/skills/infrastructure/external-adapter/SKILL.md` and use only adapter-defined flags. Production additionally requires `--approval-id` and `rollback-authorized` evidence. Reuse a known Artifact; never rebuild during rollback.

## Required inputs and evidence

- Work Item or Incident, service, environment, provider/deployment target, current deployment ID and Digest.
- Previously validated target Artifact ID/Digest and its Source Commit/provenance.
- Approved rollback trigger, owner/authorization, service order, and stop conditions.
- Contract, dependency, database/migration compatibility analysis and post-rollback verification plan.
- For Production, the explicit human authorization required by Production Safety Policy.

## Safety prerequisites

- Confirm the target is a real previously valid immutable Artifact compatible with current data and dependent services.
- Stop and `ASK_HUMAN` when rollback is irreversible, unsafe, or creates material product/data risk.
- Follow dependency and migration order; there is no Emergency bypass around safety Gates.
- Redact credentials, tokens, and sensitive production data.

## Output data and evidence

Return status, provider, rollback run ID/URL, environment/service, from/to Artifact IDs and Digests, target Source Commit, authorization reference, timestamps, sanitized logs/events, and required verification handoff.

## Gate and failure

- A real provider may return execution `PASS`, but rollback is not complete until `verify` passes Health, Smoke, metrics/error, and applicable business checks.
- Return `FAIL` for a real failed rollback, `BLOCKED` for unsafe or incomplete prerequisites, and `NOT_CONFIGURED` for unavailable provider access.
- A failed/unsafe rollback remains an Incident and requires Troubleshooting or `ASK_HUMAN`; never claim restored service without verification.
- Preserve the Stub JSON and exit code as evidence. It may return `NOT_CONFIGURED`, `BLOCKED`, or input-validation `FAIL`; it never returns PASS or real rollback evidence.
