# Environment Gates

Canonical states are `NOT_EVALUATED`, `PASS`, `FAIL`, `BLOCKED`, `NOT_CONFIGURED`, and `NOT_APPLICABLE`. `NOT_APPLICABLE` requires reason and approver/evidence where relevant.

| Gate | Required evidence |
|---|---|
| `LOCAL_READY` | Build, Lint, Unit, Service Integration, service startup, applicable local Scenario/Migration |
| `DAILY_READY` | All affected services deployed; Health, Contract, Cross-Service Integration, Requirement Scenario |
| `STAGING_READY` | Deploy, Health, Smoke, E2E, Regression, Compatibility, DB Migration, rollback, monitoring |
| `PRODUCTION_APPROVED` | Human approval bound to Manifest, Source Commits, Digests, migrations, rollout order |
| `PRODUCTION_VERIFIED` | Actual Digest, Health, Smoke, Metrics/Error, business verification, stable observation |

Any FAIL enters Troubleshooting. A code change requires affected Tests/CI and a new Artifact before revalidation. `NOT_CONFIGURED` and `BLOCKED` cannot be promoted.
