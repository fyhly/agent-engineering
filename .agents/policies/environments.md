# Environments Policy

The only promotion order is `Local → Daily → Staging → Production`.

- Local: development, Build, Lint, Unit, Service Integration, startup, local scenario, applicable migration.
- Daily: all affected services, Health, Contract, Cross-Service Integration, Requirement Scenario.
- Staging: production-like Deploy, Health, Smoke, E2E, Regression, Compatibility, migration, rollback, monitoring.
- Production: human approval, exact Artifact Digest, Health, Smoke, Metrics/Error, business verification, stable observation.

An environment that is not connected is `NOT_CONFIGURED`, not PASS. Promotion requires the explicit Gate in `environment-gates.md`; no Incident shortcut exists.
