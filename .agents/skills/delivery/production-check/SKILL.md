---
name: production-check
description: Perform post-deployment production verification checks bound to an approved Release Manifest and immutable Artifact Digests. Use after Production deploy before PRODUCTION_VERIFIED or DONE.
---

# Production Check

## Operation

Use operation `production-check` after Production deployment.

```text
python3 .agents/skills/infrastructure/external-adapter/scripts/adapter_stub.py production-check \
  --provider <provider> --service <service> --environment production \
  --artifact-digest <sha256-digest> --deployment-id <deployment-id> \
  --release-manifest <reference> --approval-id <approval-id> \
  --evidence staging-gate=<reference> \
  --evidence production-deploy=<reference>
```

Read `.agents/skills/infrastructure/external-adapter/SKILL.md` and use only adapter-defined flags. This operation neither grants human approval nor bypasses deploy/verify contracts.

## Required inputs and evidence

- Work Item Release Manifest, rollout/rollback plans, all affected services, target default-Branch Source Commits, Artifact IDs, and immutable Digests.
- `STAGING_READY` evidence for the same Digests.
- Explicit human approval identity/reference, timestamp, scope, and binding to Manifest, Digests, migrations, and order.
- Production deployment IDs, observed Digests, Health, Smoke, Metrics/Error, business verification, and stability observation requirements.

## Safety prerequisites

- Reject missing, expired, changed, or mismatched approval and any Manifest/Digest drift.
- Require the same Digest promoted through Daily and Staging; never rebuild for Production.
- Execute no Emergency shortcut. Protect secrets and sensitive production evidence.

## Output data and evidence

Return status, Manifest identity, approval reference, services and Source Commit/Digest bindings, checked observations, provider run/query IDs and URLs, timestamps, sanitized evidence, and exact blocking conditions.

## Gate and failure

- `PASS` requires real observed Digests plus Health, Smoke, Metrics/Error, business verification, and stable observation evidence before `PRODUCTION_VERIFIED` or DONE.
- Return `FAIL` for real failed production checks, `BLOCKED` for missing/mismatched approval or evidence, and `NOT_CONFIGURED` for unavailable providers.
- Preserve the Stub JSON and exit code as evidence. It may return `NOT_CONFIGURED`, `BLOCKED`, or input-validation `FAIL`; it never returns PASS or real production evidence.
