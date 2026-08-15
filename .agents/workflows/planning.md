# Planning Workflow

## Contract

| Field | Value |
|---|---|
| Inputs | Analyzed Work Item, confirmed services, decisions, dependencies, and Acceptance Criteria |
| Roles | Planner; Architect reviews cross-service/Contract choices; Tester reviews Test Plans |
| Policies | Architecture, Service Boundary, Compatibility, Testing, Decision-Making, DoR |
| Templates | Issue, Plan, Decision, ADR |
| Outputs | Overview Plan, dependency graphs, and one independent Issue/Plan pair per development unit |

## Flow

1. Create service Issues that are small, independent, testable, and reviewable; allow multiple Issues for one service.
2. Maintain separate development and release dependency graphs.
3. Create an overview Plan and exactly one implementation Plan per Issue.
4. Each Plan defines approach, affected modules, API/Event/DB changes, error handling, Test Plan, migration, rollback, risks, and DoD.
5. Establish the traceability chain `Issue → Plan → Branch → Worktree → PR`.

## Gate

All Definition of Ready checks pass and every implementation Issue has its own Plan and dependency status.

## Failure

Missing product intent returns to Clarification; major architecture/Contract choice enters `ASK_HUMAN`; incomplete evidence keeps the Issue out of READY.
