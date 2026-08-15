# Maintenance: <title>

- ID: `<MAINT-id>`
- Status: `DRAFT`

## Maintained Object

- Current version/state:
- Target version/state:

## Scope / Non-goals

## Acceptance Criteria

- [ ] Build/runtime compatibility is verified.
- [ ] Applicable rollback is verified.

## Analysis Artifacts

- Version differences, compatibility/security risks, impact, migration, and rollback conditions Source of Truth: `analysis.md`
- Decisions: `decisions.md`

Do not duplicate the analysis body in this primary Maintenance file.

## Status File

`status.yaml` schema:

```yaml
schema_version: 1
id: <MAINT-id>
type: maintenance
status: DRAFT
phase: INTAKE
updated_at: <ISO-8601>
issues: {}
compatibility_status: NOT_EVALUATED
migration_status: NOT_EVALUATED
rollback_status: NOT_EVALUATED
gates:
  definition_of_ready: NOT_EVALUATED
  local: NOT_EVALUATED
  daily: NOT_EVALUATED
  staging: NOT_EVALUATED
  production_approval: NOT_EVALUATED
  production_verification: NOT_EVALUATED
blockers: []
```
