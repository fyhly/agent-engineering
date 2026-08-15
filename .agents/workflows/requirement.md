# Requirement Workflow

## Contract

| Field | Value |
|---|---|
| Inputs | Requirement input, Acceptance Criteria, system knowledge, repository baselines, and decisions |
| Roles | Analyst → Architect → Planner → Developer / Tester → Reviewer; Documenter as needed |
| Policies | Architecture, Decision-Making, Service Boundary, Compatibility, DoR, DoD |
| Templates | Requirement, Issue, Plan, Decision, ADR, Release |
| Outputs | Confirmed impact, overview Plan, Issue/Plan pairs, dependency graphs, delivery and verification evidence |

## Flow

1. Structure Goal, Scope, Non-goals, Constraints, and Acceptance Criteria.
2. Read `docs/system/`, relevant architecture/design/ADR, then inspect `repos/` to confirm affected services.
3. Resolve Clarification and Decision items; use RFC/ADR only when their policies apply.
4. Split the Requirement into small, independent, testable, reviewable service Issues. The same service may have multiple Issues.
5. Create `plans/overview.md` and one Plan per Issue, including Test Plan, dependencies, compatibility, rollout, and rollback.
6. Enforce Definition of Ready before Development.
7. Aggregate Issue results through Review, Release, environment promotion, production verification, and Definition of Done.

## Gate

Development starts only after Definition of Ready. Completion requires every Issue and the parent Requirement to satisfy applicable Definition of Done and environment gates.

## Failure

Analysis uncertainty returns to Clarification/Decision; implementation or verification failure enters Troubleshooting.
