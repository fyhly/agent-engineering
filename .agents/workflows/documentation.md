# Documentation Workflow

## Contract

| Field | Value |
|---|---|
| Inputs | Documentation intent/impact, Work Item/Issue/Plan/Diff, code/test evidence, existing documents, and accepted decisions |
| Roles | Documenter; Analyst/Developer/Tester/Reviewer may wear the role |
| Policies | Documentation as canonical router; Decision-Making for conflicts |
| Templates | Existing canonical document; ADR/Postmortem/Work Item template only when that document type applies |
| Outputs | Search evidence, canonical path, update/link/create result, changed paths, consistency result, and decision request |

## Trigger

The user asks to record, preserve, document, or update project knowledge, or another Workflow discovers documentation impact.

## Flow

```text
Classify Content
→ Find Existing Source of Truth
→ Prefer Updating Existing Document
→ Update
→ Check Related Documents
→ Consistency Review
→ Commit
```

1. Use `policies/documentation.md` as the sole routing authority and run `documentation/find-document` before creating a file.
2. Classify the result as `UPDATE`, `CREATE`, `LINK`, `NO_CHANGE`, or `CONFLICT`.
3. Use `documentation/maintain-docs`, then run the read-only `documentation/consistency-check`.
4. Record searched scope, canonical path, changed paths, evidence, and check result.

## Gate

Pass only when routing is correct, no duplicate body exists, links and related facts are consistent, and no conflict remains. `NOT_APPLICABLE` requires a reason and checked scope.

## Failure

Ordinary drift returns to maintenance. A product, architecture, Contract, ownership, or unresolved Source-of-Truth conflict enters `ASK_HUMAN`; consistency-check failure must be repaired and rerun before Commit.
