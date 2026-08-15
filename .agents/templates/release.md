# Release Artifacts

Release information belongs at `work/<type>/<id>/release/` and is created only for deploying Work Items.

## `manifest.yaml`

```yaml
version: 1
work_item: <id>
services:
  - service: <name>
    target_branch: <default-branch>
    source_commit: <merged-commit>
    artifact_id: <real-id-or-NOT_CONFIGURED>
    artifact_digest: <sha256:...-or-NOT_CONFIGURED>
    release_order: 1
gates:
  local: NOT_EVALUATED
  daily: NOT_EVALUATED
  staging: NOT_EVALUATED
  production_approval: NOT_EVALUATED
  production_verification: NOT_EVALUATED
```

## `rollout.md`

Required schema:

```text
# Rollout: <work-item-id>

## Scope and Artifact Provenance
<target branches, final Source Commits, Artifact IDs, Digests>

## Service Order
| Order | Service | Artifact Digest | Dependency | Gate |

## Compatibility and Migrations
<API/Event/DB/config compatibility and exact migration order>

## Environment Plan
<Daily, Staging, Production actions and verification>

## Rollback
<triggers, Artifact, service/data order, owner, and verification>

## Production Approval
<human approver, timestamp, and exact Manifest identity>
```

## `verification.md`

Required schema:

```text
# Release Verification: <work-item-id>

| Environment | Service | Deployment/Run ID | Expected Digest | Observed Digest | Status | Timestamp | Evidence |
|---|---|---|---|---|---|---|---|

## Failures and Troubleshooting
<failure evidence, diagnosis, repair/rollback, and rerun links>

## Production Verification
<Health, Smoke, Metrics/Error, business verification, and stability evidence>
```

Every row uses a canonical Gate state. Missing real providers or IDs are `NOT_CONFIGURED`/`BLOCKED`, never PASS; `NOT_APPLICABLE` includes its reason.
