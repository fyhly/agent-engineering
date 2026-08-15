---
name: deploy
description: Promote an immutable release Artifact to Daily, Staging, or Production through the configured deployment provider. Use only in environment order with the exact Digest recorded in the parent Work Item Release Manifest.
---

# Deploy

## Operation

Use operation `deploy` for target environment `daily`, `staging`, or `production`.

```text
python3 .agents/skills/infrastructure/external-adapter/scripts/adapter_stub.py deploy \
  --provider <provider> --service <service> --work-item <work-item> \
  --commit <merged-source-commit> \
  --environment <daily|staging|production> --artifact-digest <sha256-digest> \
  --release-manifest <reference> --evidence artifact-recorded=<reference> \
  <required-environment-gate-and-approval-flags>
```

Read `.agents/skills/infrastructure/external-adapter/SKILL.md` and use only adapter-defined flags. Staging adds `daily-gate` evidence; Production adds `staging-gate` evidence and `--approval-id`. Deployment never builds an Artifact.

## Required inputs and evidence

- Work Item Release Manifest, service, target environment, deployment target, rollout order, and provider reference.
- Target default-Branch Source Commit, Artifact ID, and immutable Digest from `artifact-build`.
- Required preceding Gate evidence: Local before Daily, `DAILY_READY` before Staging, and `STAGING_READY` before Production.
- Rollback target/plan and migration/compatibility evidence.
- For Production, `approval-id` and `staging-gate` evidence bound to the exact Manifest, Source Commits, Digests, migrations, and order.

## Safety prerequisites

- Confirm the requested Digest exactly matches the Manifest and every previous environment; never rebuild or substitute a tag.
- Follow Daily → Staging → Production without skipping a Gate. There is no Emergency bypass.
- Reject expired or mismatched Production approval, unsafe migration order, unknown rollback, or incomplete affected-service ordering.
- Redact secrets and provider credentials.

## Output data and evidence

Return status, provider, deployment/run ID and URL, service, environment, target, Source Commit, requested and observed Digest, rollout step, timestamps, sanitized logs/events, and approval reference when Production.

## Gate and failure

- A real deployment result may be `PASS`, `FAIL`, or `BLOCKED`; `PASS` means deployment completed only and does not satisfy the environment verification Gate.
- Return `NOT_CONFIGURED` when provider access is unavailable and `BLOCKED` for missing Gate, approval, provenance, order, or rollback prerequisites.
- On real failure, enter Troubleshooting and evaluate rollback; do not advance environments.
- Preserve the Stub JSON and exit code as evidence. It may return `NOT_CONFIGURED`, `BLOCKED`, or input-validation `FAIL`; it never returns PASS or real deployment evidence.
