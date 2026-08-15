# Compatibility Policy

- Identify API, Event, database, configuration, runtime, and artifact compatibility in every affected Plan.
- Prefer backward-compatible expansion before removal; version public Contracts when compatibility cannot be preserved.
- Separate development dependencies from release order.
- Consider Consumer First, Producer Second, DB expand/migrate/contract, Event/API versioning, and reverse rollback order.
- A Breaking Change or unresolved compatibility trade-off requires `ASK_HUMAN`.
- Contract and compatibility evidence are mandatory before cross-service promotion.
