# Intake Workflow

## Contract

| Field | Value |
|---|---|
| Inputs | User request or observed engineering event, urgency, and available evidence |
| Roles | Analyst; Documenter for documentation-only intent |
| Policies | Architecture, Decision-Making, Documentation |
| Templates | Requirement, Bug, Incident, Tech Debt, or Maintenance |
| Outputs | Classified intent, preserved input, owner, initial context, and unresolved questions |

## Flow

1. Classify it as Requirement, Bug, Incident, Tech Debt, or Maintenance; no sixth Work Item type is allowed.
2. Preserve the original input and identify Goal, Scope, urgency, and known evidence.
3. Route documentation-only intent to `documentation.md`.
4. Use `NEEDS_CLARIFICATION` when intent is unknown and `NEEDS_DECISION` when authority belongs to the user.
5. Create the type-specific Work Item context, then hand off to its Workflow.

## Gate

The type and owner are unambiguous, or the task is explicitly blocked with a decision request. Initial Workspace Bootstrap is the sole exception to creating a Work Item before the mechanism exists.

## Failure

Unknown intent becomes `NEEDS_CLARIFICATION`; a choice outside Agent authority becomes `NEEDS_DECISION/ASK_HUMAN`. Do not create a speculative Work Item or sixth type.
