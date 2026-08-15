# Decision-Making Policy

## Agent authority

The Agent decides ordinary naming, private code organization, unit-test structure, small semantics-preserving refactors, established project conventions, and internal error handling that does not change public behavior.

Long-lived but non-major choices may be decided with an explicit record and an ADR only when ADR Policy applies.

## ASK_HUMAN

Ask for conflicting or ambiguous product behavior, Scope expansion, Breaking Changes, major public API/Event changes, core data/service-boundary/architecture changes, new critical infrastructure, material cost/security/production trade-offs, unresolved baseline conflicts, missing facts that cannot be safely inferred, exhausted debugging budget, and Production Approval.

A request must include the question, facts, options, trade-offs, recommendation, reason, and implementation impact. `NEEDS_CLARIFICATION` means intent is unknown; `NEEDS_DECISION` means choice authority belongs to the user.
