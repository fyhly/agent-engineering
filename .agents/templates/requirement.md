# Requirement: <title>

- ID: `<REQ-id>`
- Status: `DRAFT`
- Requested by:
- Created:

## Original Input

<verbatim or linked input>

## Analysis Artifact

- Goal, Scope, Non-goals, Constraints, Acceptance Criteria, impact, dependencies, risks, and open questions Source of Truth: `analysis.md`
- Decisions: `decisions.md`

Do not duplicate the analysis body in this primary Requirement file.

## Status File

`status.yaml` schema:

```yaml
schema_version: 1
id: <REQ-id>
type: requirement
status: DRAFT
phase: INTAKE
updated_at: <ISO-8601>
issues: {}
gates:
  definition_of_ready: NOT_EVALUATED
  local: NOT_EVALUATED
  daily: NOT_EVALUATED
  staging: NOT_EVALUATED
  production_approval: NOT_EVALUATED
  production_verification: NOT_EVALUATED
blockers: []
```

Use only states allowed by the applicable Workflow and Policies. `NOT_APPLICABLE` requires a reason in `blockers` or linked evidence.
