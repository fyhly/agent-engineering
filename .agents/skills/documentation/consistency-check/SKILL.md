---
name: consistency-check
description: Verify documentation routing, uniqueness, links, and factual consistency after a proposed documentation change. Use before committing Documentation Maintenance changes. Read-only by default.
---

# Consistency Check

## Inputs

- Proposed changed paths and diff.
- The `find-document` result and `maintain-docs` summary.
- `.agents/policies/documentation.md`, related documents, code, and Decision evidence.

## Behavior

1. Verify that every changed path follows the Documentation Policy and Work Item or service ownership rules.
2. Search for duplicate bodies and competing Sources of Truth.
3. Compare changed claims with related documents, current code, accepted Decisions, links, and referenced paths.
4. Verify that service documentation was changed in its Issue Worktree, historical ADR decisions were preserved, and Incident Postmortem content was not copied into `docs/postmortems/`.
5. Classify the result as `PASS`, `FAIL`, `BLOCKED`, `ASK_HUMAN`, or justified `NOT_APPLICABLE`.

## Outputs

Return:

- overall result;
- checked scope and changed paths;
- routing, duplication, link, and factual consistency findings;
- evidence for each blocking finding;
- exact files or decisions requiring follow-up.

## Failure and ASK_HUMAN

- Return `FAIL` with actionable paths when ordinary documentation drift or broken links can be corrected through maintenance.
- Return `BLOCKED` when required evidence cannot be inspected.
- Enter `ASK_HUMAN` for product, architecture, public Contract, ownership, or unresolved Source-of-Truth conflicts.
- Use `NOT_APPLICABLE` only with a checked scope and explicit reason.

## Boundaries

- Remain read-only: do not edit, create, move, commit, or delete files.
- Do not weaken a finding to make the check pass.
- Do not treat Mock, unavailable external evidence, or an unchecked location as proof of consistency.
- Do not introduce a platform, template, script, top-level directory, or Work Item type.
