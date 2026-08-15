---
name: maintain-docs
description: Update canonical project documentation after its Source of Truth has been identified. Use after find-document returns an actionable documentation result and the change is authorized.
---

# Maintain Docs

## Inputs

- An authorized documentation change.
- The `find-document` result, including classification, searched scope, canonical path, and evidence.
- Relevant Work Item, Issue, service, code, Decision, and related documents.

## Behavior

1. Read `.agents/policies/documentation.md` and reject routing that conflicts with it.
2. Stop on `CONFLICT` or incomplete search evidence; do not edit until the conflict is resolved.
3. For `UPDATE`, modify the existing canonical document. For `LINK`, add only the necessary reference. For `NO_CHANGE`, leave files untouched.
4. For `CREATE`, create one document only when no applicable Source of Truth exists, using the policy-selected location.
5. For service-internal knowledge, treat `repos/<service>/docs/` as the logical destination but edit the corresponding Issue Worktree under `worktrees/<work-item>/<issue>-<service>/`.
6. Preserve historical ADR decisions, Work Item ownership, and the Incident Postmortem boundary.
7. Return the changed paths and related documents to `consistency-check`; commit only after that read-only check passes.

## Outputs

Return:

- result classification;
- canonical path and changed paths;
- concise change summary and supporting evidence;
- related documents checked or still requiring review;
- consistency-check input and any blocker.

## Failure and ASK_HUMAN

- Return `BLOCKED` when the canonical target or required Issue Worktree is unavailable.
- Enter `ASK_HUMAN` before editing when new information conflicts with product semantics, architecture, a public Contract, ownership, or an unresolved Source of Truth.
- Return `NO_CHANGE` or `LINK` instead of creating a duplicate body.

## Boundaries

- Never write directly to `repos/<service>/`.
- Never duplicate a Markdown body, silently overwrite conflicting facts, rewrite historical ADR decisions, or copy an Incident Postmortem into `docs/postmortems/`.
- Do not create a platform, template, script, top-level directory, or Work Item type.
- Do not commit before `consistency-check` passes; the Documentation Workflow owns the final commit step.
