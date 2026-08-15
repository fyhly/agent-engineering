# Tech Debt: <title>

- ID: `<TECH-id>`
- Status: `DRAFT`

## Current Problem

## Target State

## Analysis Artifacts

- Evidence, cost, Scope/Non-goals, risks, compatibility, migration, and measurable engineering Acceptance Criteria Source of Truth: `analysis.md`
- Decisions: `decisions.md`

Do not duplicate the analysis body in this primary Tech Debt file.

## Status File

`status.yaml` schema:

```yaml
schema_version: 1
id: <TECH-id>
type: tech-debt
status: DRAFT
phase: INTAKE
updated_at: <ISO-8601>
issues: {}
measures:
  baseline: <measured-current-state>
  target: <measured-target-state>
  result: NOT_EVALUATED
gates:
  definition_of_ready: NOT_EVALUATED
  local: NOT_EVALUATED
  daily: NOT_EVALUATED
  staging: NOT_EVALUATED
  production_approval: NOT_EVALUATED
  production_verification: NOT_EVALUATED
blockers: []
```
