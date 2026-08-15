---
name: issue-planning
description: Decompose an analyzed Work Item into traceable service Issues and one implementation Plan per Issue. Use after impact-analysis confirms affected services, including when one service needs multiple independent Issues.
---

# Issue Planning

## Inputs

- Analyzed Work Item and `impact-analysis` output.
- Acceptance Criteria, confirmed services, Contracts, dependencies, risks, and accepted Decisions.

## Preconditions

- Read `.agents/workflows/planning.md` and the applicable type Workflow.
- Apply `.agents/policies/architecture.md`, `decision-making.md`, `definition-of-ready.md`, `service-boundary.md`, and `testing.md`.
- Use `.agents/templates/issue.md` and `.agents/templates/plan.md`.
- Stop while impact status is not `PASS` or a blocking decision remains unresolved.

## Steps

1. Split the Work Item into small, independent, testable, reviewable service Issues; create multiple Issues for one service when their scopes are independently developable and reviewable.
2. Give every Issue exactly one Plan, Branch, Worktree path, and PR placeholder using the established traceability fields.
3. Maintain separate development and release dependency graphs; record which Issues may proceed in parallel.
4. Write an overview Plan and one decision-complete Plan per Issue, covering approach, affected modules, API/Event/DB changes, errors, tests, migration, compatibility, rollout, rollback, risks, ADRs, and DoD.
5. Evaluate every Issue against Definition of Ready and leave incomplete Issues non-READY with exact blockers.

## Structured Output

Return one mapping with:

```yaml
status: READY | NEEDS_CLARIFICATION | NEEDS_DECISION | BLOCKED
work_item_id: string
overview_plan: string
issues:
  - {id: string, service: string, issue_path: string, plan_path: string,
     branch: string, worktree: string, pr: string, status: string}
development_dependencies: [{from: string, to: string, reason: string}]
release_dependencies: [{from: string, to: string, reason: string}]
parallel_groups: [[string]]
dor_failures: [{issue: string, checks: [string]}]
```

## Failure and ASK_HUMAN

- Return `BLOCKED` when confirmed impact, required evidence, or a parent Work Item location is unavailable.
- Use Clarification or `ASK_HUMAN` for ambiguous product behavior, Scope expansion, Breaking Changes, major Contracts, ownership, architecture, or unresolved dependency choices.
- Do not mark an Issue READY merely because implementation could start.

## Boundaries

- Write only Issue and Plan specifications under the authorized parent Work Item.
- Do not treat the Requirement as a super-Issue or collapse multiple same-service Issues into one shared Branch, Worktree, or PR.
- Do not create branches, Worktrees, commits, external Issues, or PRs, and do not implement code.
- Do not add Work Item types, top-level directories, platforms, templates, or scripts.
