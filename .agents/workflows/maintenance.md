# Maintenance Workflow

## Contract

| Field | Value |
|---|---|
| Inputs | Maintained object, current/target version or state, compatibility evidence, and operational constraints |
| Roles | Analyst → Planner → Developer / Tester → Reviewer; Architect for material compatibility impact |
| Policies | Compatibility, Testing, Deployment, Rollback, DoR, DoD |
| Templates | Maintenance, Issue, Plan, Decision, Release |
| Outputs | Issue/Plan pairs, compatibility and migration evidence, implementation, and applicable release verification |

## Flow

1. Identify the dependency, runtime, configuration, or operational object and current/target versions.
2. Analyze compatibility, security, migration, and rollback risk.
3. Create service Issues and one Plan per Issue.
4. Implement with tests and verify build, runtime, compatibility, and environment behavior.
5. Follow Review, Merge, Release, and applicable Promotion Workflows.

## Gate

Maintenance may not bypass Tests, CI, Review, compatibility checks, or environment gates.

## Failure

Unknown compatibility or unsafe migration is `BLOCKED/ASK_HUMAN`; execution and validation failures enter Troubleshooting.
