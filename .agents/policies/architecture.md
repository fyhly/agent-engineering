# Architecture Policy

## Invariants

- The only core top-level areas are `.agents/`, `docs/`, `work/`, `repos/`, and `worktrees/`.
- Do not create top-level `contracts/`, `scripts/`, `config/`, `releases/`, `system/`, `adr/`, or `.agents/contracts/`.
- Do not add an independent Agent platform, daemon, control plane, database, scheduler, or Web UI.
- System knowledge belongs in `docs/system/`; Workspace/cross-service ADRs belong in `docs/adr/`; Issue/Plan/Release belong to a Work Item.
- Service implementation truth is in `repos/<service>/`; writable changes are in Issue worktrees.

Architecture changes require evidence and the applicable Decision/RFC/ADR process. Unresolvable conflict with the baseline is `ASK_HUMAN`. Initial Bootstrap is limited to Workspace mechanics and still requires tests, Review, truthfulness, and conformance review.
