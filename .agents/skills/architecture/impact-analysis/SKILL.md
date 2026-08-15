---
name: impact-analysis
description: Confirm which services and Contracts a Work Item affects. Use before Issue decomposition for Requirements, Bugs, Incidents, Tech Debt, or Maintenance; always validate docs/system candidates against real code in repos. Read-only by default.
---

# Impact Analysis

## Inputs

- Work Item type, ID, Goal, Scope, Constraints, and Acceptance Criteria.
- Known evidence, service hints, open questions, and accepted Decisions.

## Preconditions

- Read `AGENTS.md`, the architecture baseline, `.agents/workflows/intake.md`, and the applicable type Workflow.
- Apply `.agents/policies/architecture.md`, `service-boundary.md`, and `decision-making.md`.
- Do not proceed past unresolved intent or a decision owned by the user.

## Steps

1. Read `docs/system/services.yaml`, `dependencies.yaml`, `environments.yaml`, relevant domains, architecture, design, and ADRs to identify candidate services.
2. Inspect each candidate in `repos/<service>/`, including applicable service instructions, entry points, API/Event schemas, callers, consumers, persistence, and tests.
3. Confirm or exclude every candidate with code evidence; expand the search when code reveals additional producers, consumers, or dependencies.
4. Identify affected Contracts, compatibility concerns, data/service ownership, development dependencies, release dependencies, risks, and verification scope.
5. Separate factual gaps from product or architecture decisions and route them through Clarification or `ASK_HUMAN`.

## Structured Output

Return one mapping with:

```yaml
status: PASS | NEEDS_CLARIFICATION | NEEDS_DECISION | BLOCKED
work_item_id: string
candidate_services: [{service: string, documentation_evidence: [string]}]
confirmed_services: [{service: string, code_evidence: [string], impact: [string]}]
excluded_services: [{service: string, reason: string, evidence: [string]}]
contracts: [{owner: string, consumers: [string], change: string, compatibility: string}]
development_dependencies: [string]
release_dependencies: [string]
risks: [string]
open_questions: [string]
```

## Failure and ASK_HUMAN

- Return `BLOCKED` when required system knowledge or repositories cannot be inspected; do not invent evidence.
- Use `NEEDS_CLARIFICATION` when intent is unknown and `NEEDS_DECISION` for the cases in `decision-making.md`.
- Enter `ASK_HUMAN` for unresolved documentation/code conflicts that imply product, Contract, ownership, or architecture change.

## Boundaries

- Remain read-only; do not edit code, documentation, Work Items, branches, or external systems.
- Never confirm impact from service names or `docs/system/` alone; `repos/` code validation is mandatory.
- Do not decide Breaking Changes, service-boundary changes, public Contracts, or critical infrastructure.
- Hand confirmed output to `architecture/issue-planning`; do not implement or create PRs.
