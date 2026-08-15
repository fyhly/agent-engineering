---
name: verify
description: Verify a deployed Artifact against the required Daily, Staging, or Production environment checks using real provider evidence. Use after deploy and before marking an environment Gate ready.
---

# Verify

## Operation

Use operation `verify` for one deployment and environment.

```text
python3 .agents/skills/infrastructure/external-adapter/scripts/adapter_stub.py verify \
  --provider <provider> --service <service> --work-item <work-item> \
  --environment <daily|staging|production> --artifact-digest <sha256-digest> \
  --deployment-id <deployment-id> --release-manifest <reference>
```

Read `.agents/skills/infrastructure/external-adapter/SKILL.md` and use only adapter-defined flags. Do not replace unavailable observations with expected values.

## Required inputs and evidence

- Work Item, Release Manifest, service, environment, deployment/run ID, Source Commit, and expected immutable Digest.
- Environment-specific required checks from `.agents/policies/environment-gates.md`.
- Real endpoints/provider references, scenario expectations, observation window, and prior deployment evidence.
- For cross-service checks, all affected service Digests and rollout state.

## Safety prerequisites

- Confirm the deployed/observed Digest equals the Manifest Digest before evaluating behavior.
- Execute every applicable required check; justify `NOT_APPLICABLE` with reason and approval/evidence where relevant.
- Protect secrets and sensitive production data in evidence.

## Output data and evidence

Return aggregate status, environment, service/deployment, expected and observed Digests, observation window, and each check's name, result, timestamp, provider run/query ID or URL, measurements, and sanitized evidence.

## Gate and failure

- Return `PASS` only when every applicable required real check passed and the observed Digest matches.
- Return `FAIL` for a real failed check, `BLOCKED` for pending/missing/mismatched evidence, and `NOT_CONFIGURED` when required provider access is absent.
- `FAIL` enters Troubleshooting; `BLOCKED` and `NOT_CONFIGURED` stop promotion. Deployment success alone is never verification PASS.
- Preserve the Stub JSON and exit code as evidence. It may return `NOT_CONFIGURED`, `BLOCKED`, or input-validation `FAIL`; it never returns PASS or real verification evidence.
