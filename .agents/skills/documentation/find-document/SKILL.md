---
name: find-document
description: Locate the canonical Source of Truth before recording or updating project knowledge. Use for documentation requests, before creating Markdown, or when existing documents may overlap or conflict. Read-only by default.
---

# Find Document

## Inputs

- Documentation intent or proposed content.
- Relevant Work Item, Issue, service, code, Decision, or existing document context.
- Optional search scope supplied by the caller.

## Behavior

1. Read `.agents/policies/documentation.md` and use it as the sole routing authority.
2. Classify the content, then search the routed Source-of-Truth location before broader related locations.
3. Inspect relevant code, Decisions, and links needed to distinguish current facts from stale or duplicate documentation.
4. Select one result: `UPDATE`, `CREATE`, `LINK`, `NO_CHANGE`, or `CONFLICT`.
5. Prefer an existing canonical document. Recommend `CREATE` only after the applicable locations were searched and no Source of Truth exists.

## Outputs

Return:

- result classification;
- searched scope;
- canonical path or routed target;
- selection reason and supporting evidence;
- duplicate or conflicting candidates;
- recommended next action.

## Failure and ASK_HUMAN

- Return `BLOCKED` when required files, repositories, or evidence cannot be inspected.
- Return `CONFLICT` and enter `ASK_HUMAN` for product, architecture, public Contract, ownership, or unresolved Source-of-Truth conflicts.
- Do not claim that no document exists when the applicable policy routes were not searched.

## Boundaries

- Remain read-only unless a caller explicitly starts a separate maintenance step.
- Do not create, edit, move, commit, or delete files.
- Do not invent a new documentation category, top-level directory, platform, template, script, or Work Item type.
- Do not resolve conflicting facts by silently choosing one source.
