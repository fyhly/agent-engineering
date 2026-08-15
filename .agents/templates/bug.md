# Bug: <title>

- ID: `<BUG-id>`
- Status: `DRAFT`
- Environment:
- Severity:

## Observed Behavior

## Expected Behavior

## Impact

## Investigation Artifacts

- Evidence, reproduction, hypothesis, investigation, root cause, and Regression Test proof Source of Truth: `investigation.md`
- Decisions: `decisions.md`

Do not duplicate the investigation body in this primary Bug file.

## Acceptance Criteria

- [ ] Original failure no longer occurs.
- [ ] Regression Test passes after the fix.

## Status File

`status.yaml` schema:

```yaml
schema_version: 1
id: <BUG-id>
type: bug
status: DRAFT
phase: INTAKE
updated_at: <ISO-8601>
issues: {}
debugging:
  reproduction: NOT_EVALUATED
  root_cause: NOT_EVALUATED
  regression_test: NOT_EVALUATED
  attempts: []
gates:
  definition_of_ready: NOT_EVALUATED
  local: NOT_EVALUATED
  daily: NOT_EVALUATED
  staging: NOT_EVALUATED
  production_approval: NOT_EVALUATED
  production_verification: NOT_EVALUATED
blockers: []
```
