---
name: ci-status
description: Query and evaluate CI checks for an exact pull-request Commit through the configured SCM or CI provider. Use in the CI Loop before Review, Merge, or release eligibility is claimed.
---

# CI Status

## Operation

Use operation `ci-status`.

```text
python3 .agents/skills/infrastructure/external-adapter/scripts/adapter_stub.py ci-status \
  --provider <provider> --repository <repository> --commit <head-commit> \
  --pr-id <pr-id> --ci-run-id <ci-run-id>
```

Read `.agents/skills/infrastructure/external-adapter/SKILL.md` and use only adapter-defined flags. Do not query an unspecified Commit or substitute local test results for CI.

## Required inputs and evidence

- Provider and repository/service identity.
- PR ID/URL, source and target Branches, and exact expected head Commit.
- Required check names from repository policy, including applicable Lint, Build, Unit, Integration, and Contract checks.
- Optional provider run/check IDs when following a known execution.

## Safety prerequisites

- Confirm the PR still points to the expected Commit; stale checks from another Commit are invalid.
- Treat missing, skipped, cancelled, pending, or unknown required checks as non-passing.
- Keep provider credentials out of returned commands and evidence.

## Output data and evidence

Return aggregate status, provider, repository, PR ID/URL, evaluated Commit, and for every required check its name, conclusion, run/check ID, URL, start/end timestamps, and sanitized failure evidence.

## Gate and failure

- Return `PASS` only when every required real provider check passed on the exact expected Commit.
- Return `FAIL` when a required real check failed, `BLOCKED` when checks are pending/missing/stale or prerequisites disagree, and `NOT_CONFIGURED` when no provider connection exists.
- A CI failure enters Troubleshooting; it never advances to Merge or Release.
- Preserve the Stub JSON and exit code as evidence. It may return `NOT_CONFIGURED`, `BLOCKED`, or input-validation `FAIL`; it never returns PASS or real CI evidence.
