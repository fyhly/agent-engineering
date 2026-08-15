# Tech Debt Workflow

## Contract

| Field | Value |
|---|---|
| Inputs | Current engineering cost/risk, code evidence, target state, and measurable outcome |
| Roles | Analyst → Architect → Planner → Developer / Tester → Reviewer |
| Policies | Architecture, Service Boundary, Compatibility, Testing, DoR, DoD |
| Templates | Tech Debt, Issue, Plan, Decision, ADR, Release |
| Outputs | Confirmed scope, Issue/Plan pairs, migration steps, measured improvement, and verification evidence |

## Flow

1. Describe the current cost, risk, evidence, and measurable target state.
2. Confirm affected services from system knowledge and code.
3. Split work into service Issues with engineering Acceptance Criteria.
4. Create Plans covering compatibility, incremental migration, tests, and rollback.
5. Follow Development, Troubleshooting, Review, and applicable Promotion Workflows.

## Gate

Improvement must be demonstrated by the stated engineering measures; refactoring alone is not completion evidence.

## Failure

Unmeasurable benefit or unresolved architecture trade-off blocks planning. Implementation and validation failures enter Troubleshooting; Scope expansion enters `ASK_HUMAN`.
