---
name: external-adapter
description: Validate external SCM, CI, artifact, delivery, observability, and diagnostic database operation prerequisites without contacting a provider. Use to exercise adapter contracts or report NOT_CONFIGURED/BLOCKED honestly before a real external integration exists.
---

# External Adapter

Run the bundled Stub to validate operation inputs and safety evidence. The Stub
performs no network access, file access, subprocess execution, or external
mutation. It never returns `PASS`.

```bash
python3 .agents/skills/infrastructure/external-adapter/scripts/adapter_stub.py \
  <operation> <explicit-flags> [--evidence KEY=REFERENCE ...]
```

Supported operations are `pr-create`, `ci-status`, `artifact-build`, `deploy`,
`verify`, `rollback`, `production-check`, `log-query`, `metrics-query`,
`trace-query`, and `db-query`.

Use only these explicit flags:

```text
--provider --repository --service --work-item --issue --head --base
--commit --default-branch --pr-id --ci-run-id --artifact-digest
--release-manifest --environment --deployment-id --approval-id --reason
--query --start-time --end-time --trace-id --database --evidence
```

| Operation | Required fields | Required evidence |
|---|---|---|
| `pr-create` | repository, work-item, issue, head, base, full commit | `local-gate`, `self-review` |
| `ci-status` | repository, full commit, pr-id | none |
| `artifact-build` | repository, service, default-branch, full commit | `merged`, `ci-pass`, `review-pass` |
| `deploy` | service, work-item, environment, Artifact Digest, release-manifest | `artifact-recorded`; Daily also `local-gate`; Staging also `daily-gate`; Production also `staging-gate` and approval-id |
| `verify` | service, environment, Artifact Digest, deployment-id | none |
| `rollback` | service, environment, Artifact Digest, deployment-id, release-manifest, reason | `rollback-plan`; Production also `rollback-authorized` and approval-id |
| `production-check` | service, `production`, Artifact Digest, deployment-id, release-manifest, approval-id | `production-deploy`, `staging-gate` |
| `log-query` / `metrics-query` | service, environment, query, start-time, end-time | none |
| `trace-query` | service, environment, trace-id, start-time, end-time | none |
| `db-query` | service, environment, database, query | `read-only-query` |

The Stub deliberately has no text help path: unknown arguments, including
`--help`, follow the same single-JSON `FAIL/2` contract. Use this Skill as the
canonical CLI reference.

Evidence values must be opaque references to real records, not secrets or
inline fabricated output. The Stub validates evidence names but never echoes
their values.

| Result | Exit | Meaning |
|---|---:|---|
| `NOT_CONFIGURED` | `20` | No real provider implementation or credentials exist; `--provider` may be omitted |
| `BLOCKED` | `21` | A required field, Gate, Merge record, or Production approval is missing |
| `FAIL` | `2` | An argument, commit, digest, timestamp, reference, or evidence format is invalid |

Exit `22` is reserved for `REAL_EXTERNAL_CALL_FAILED` after a future real Provider is connected. The current no-Provider Stub never makes that call.

Validation order is intentional: invalid supplied formats return `FAIL`; absence of Provider/credentials returns `NOT_CONFIGURED` as required by External Truthfulness; with a Provider selector present, missing safety fields or evidence return `BLOCKED`. The Stub still never performs or claims an external operation.

Production deploy requires the same immutable `sha256` Artifact Digest,
`staging-gate` evidence, and an explicit approval ID. This Stub does not provide
an Emergency bypass.

The implementation requires CPython 3.9 or later and the Python standard
library only. This runtime compatibility statement is not an architecture
constraint.

Run the contract tests with:

```bash
python3 -B -m unittest discover \
  -s .agents/skills/infrastructure/external-adapter/scripts \
  -p 'test_*.py'
```
