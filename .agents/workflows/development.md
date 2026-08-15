# Development Workflow

## Contract

| Field | Value |
|---|---|
| Inputs | READY Issue, its Plan/Test Plan, explicit base ref, repository baseline, and service instructions |
| Roles | Developer with Tester support; Documenter for documentation impact |
| Policies | Coding, Git, Testing, Service Boundary, Documentation, DoD |
| Templates | Issue, Plan |
| Outputs | Issue Branch/Worktree, scoped Code + Tests, local evidence, documentation result, and PR-ready commits |

## Preconditions

The Work Item and Issue satisfy Definition of Ready.

## Flow

1. Use `scm/git-worktree` to create `worktrees/<work-item>/<issue>-<service>/` from an explicit base ref.
2. Implement only the Issue Plan scope and update tests in the same change.
3. Run Build, Lint, Unit, Service Integration, and other applicable local checks.
4. On failure, enter Troubleshooting; on pass, perform Self Review.
5. Commit intentionally and hand off the Issue Branch to PR/CI/Review.

## Gate

No unrelated changes, no direct writes to `repos/`, and complete local evidence for the final Issue commit.

## Failure

Any build/test/tool failure enters Troubleshooting. Scope, product, architecture, or public-Contract ambiguity stops the affected change and enters `ASK_HUMAN`.
