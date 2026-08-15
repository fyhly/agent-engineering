# Incident: <title>

- ID: `<INC-id>`
- Status: `DETECTED`
- Severity:
- Detected at:
- Commander/owner:

## Impact

## Timeline

| Time | Event / Evidence |
|---|---|

## Current State

## Response Artifacts

- Investigation and root-cause Source of Truth: `investigation.md`
- Mitigation and stability Source of Truth: `mitigation.md`
- Permanent-fix Issues and Plans: `issues/` and `plans/`
- Release and Production Verification: `release/`
- Severe-Incident review body: `postmortem.md`

Do not duplicate those bodies in this primary Incident file.

## Follow-up Work Items

Only Requirement, Bug, Incident, Tech Debt, or Maintenance may be used.

## Status File

`status.yaml` schema:

```yaml
schema_version: 1
id: <INC-id>
type: incident
status: DETECTED
phase: DETECTION
updated_at: <ISO-8601>
severity: <severity>
impact: <summary>
mitigation_status: NOT_EVALUATED
stability_status: NOT_EVALUATED
issues: {}
gates:
  definition_of_ready: NOT_EVALUATED
  local: NOT_EVALUATED
  daily: NOT_EVALUATED
  staging: NOT_EVALUATED
  production_approval: NOT_EVALUATED
  production_verification: NOT_EVALUATED
  postmortem: NOT_EVALUATED
blockers: []
```
