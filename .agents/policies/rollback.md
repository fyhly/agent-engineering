# Rollback Policy

Every deploying Plan and Release must define triggers, owner, service order, data/migration constraints, target Artifact, and verification.

Rollback must use an identified previously valid Artifact and respect Contract/DB compatibility. Do not claim rollback success until Health, Smoke, error/metrics, and applicable business checks pass. If safe rollback is impossible or creates a material product/data risk, stop and `ASK_HUMAN`.
