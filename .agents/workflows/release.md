# Release Workflow

## Contract

| Field | Value |
|---|---|
| Inputs | Merged Source Commits on target default branches, passed CI/Review, release dependencies, and provider configuration |
| Roles | Developer/Tester prepare and verify; Reviewer checks provenance and gates; human approves Production |
| Policies | Deployment, Compatibility, Rollback, Production Safety, Environment Gates |
| Templates | Release (`manifest.yaml`, `rollout.md`, `verification.md`) |
| Outputs | One immutable Artifact per merged Source Commit, Release Manifest, rollout/rollback plan, and environment evidence |

## Flow

1. Confirm PR, CI, Review, and Merge for every release Issue.
2. Build once from each service's final Source Commit on its target default branch.
3. Record service, target branch, Source Commit, Artifact ID, Digest, order, migration, compatibility, and rollback in `release/manifest.yaml` and `rollout.md`.
4. Promote the same Digest through Daily, Staging, and Production.
5. Record real deployment and verification evidence in `verification.md`.

## Gate

Rebuilding per environment, unknown provenance, different Digests, missing human Production Approval, or unconfigured external systems block Release. Non-deploying Work Items may mark Release `NOT_APPLICABLE` with a reason.

## Failure

Build/deploy/verify failure enters Troubleshooting. Provenance mismatch or missing provider is `BLOCKED/NOT_CONFIGURED`; a new Source Commit restarts Build Once and affected gates.
