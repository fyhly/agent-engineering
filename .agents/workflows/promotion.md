# Promotion Workflow

## Contract

| Field | Value |
|---|---|
| Inputs | Release Manifest, immutable Artifact identity/Digest, rollout order, real deployment evidence, and Gate state |
| Roles | Developer/Tester execute and verify; Reviewer checks evidence; human grants Production Approval |
| Policies | Environments, Environment Gates, Deployment, Rollback, Production Safety |
| Templates | Release |
| Outputs | Daily, Staging, and Production Gate evidence bound to the same Artifact, plus production verification |

## Flow

```text
LOCAL → Gate → DAILY → Gate → STAGING → Gate
→ PRODUCTION_APPROVAL → PRODUCTION → Verification → DONE
```

Promote the exact Artifact Digest built from the merged default-branch Source Commit. Daily requires all affected services and cross-service checks; Staging requires production-like smoke, E2E, regression, compatibility, migration, rollback, and monitoring evidence. Production requires human approval bound to the Release Manifest and Digest, followed by health, smoke, metrics/error, business, and stability verification.

There is no Emergency shortcut. A failure enters Troubleshooting, then affected Tests/CI and the current environment are rerun; a new Source Commit requires a new Artifact.

## Gate

Each environment requires its explicit Gate. Production additionally requires human approval bound to the exact Manifest and Artifact.

## Failure

`FAIL` enters Troubleshooting and possible rollback. `NOT_CONFIGURED` or `BLOCKED` stops promotion; `NOT_APPLICABLE` requires a documented reason.
