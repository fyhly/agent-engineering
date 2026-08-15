# Review Workflow

## Contract

| Field | Value |
|---|---|
| Inputs | Requirement/Issue/Plan, final Diff and commit, test/CI evidence, decisions, documentation and release context |
| Roles | Developer performs Self Review; independent Reviewer performs formal Review |
| Policies | Architecture, Coding, Testing, Compatibility, Documentation, Git, DoD |
| Templates | Issue, Plan, Decision, Release |
| Outputs | Evidence-based findings, Review result, repaired commits, and merged default-branch Source Commit |

## Flow

1. Developer completes Tests and Self Review.
2. PR runs applicable CI checks.
3. An independent Reviewer checks correctness, architecture/Plan/Requirement compliance, compatibility, errors, concurrency, security, performance, tests, regression risk, and scope.
4. Blocking findings return to Developer → Tests → CI → Re-review.
5. Merge only after CI and Review pass; record the actual final Source Commit on the target default branch.

## Gate

CI is green, no Blocking Finding remains, documentation impact is resolved, and the merged commit is identifiable.

## Failure

Blocking findings return to Developer → Tests → CI → Re-review. Missing or false external evidence is `NOT_CONFIGURED/BLOCKED`, not approval.
