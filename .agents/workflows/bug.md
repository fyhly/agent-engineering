# Bug Workflow

## Contract

| Field | Value |
|---|---|
| Inputs | Observed/expected behavior, environment, impact, reproduction evidence, and affected code |
| Roles | Analyst → Debugger → Planner → Developer / Tester → Reviewer |
| Policies | Debugging, Testing, Git, Compatibility, DoR, DoD |
| Templates | Bug, Issue, Plan, Decision, Release |
| Outputs | Reproduction, root cause, Issue/Plan pairs, Regression Test, fix, and verification evidence |

## Flow

1. Capture observed versus expected behavior, environment, impact, command, and evidence.
2. Reproduce reliably and minimize the failing scope.
3. Identify the root cause before changing implementation.
4. Create affected-service Issues and one Plan per Issue.
5. Add a Regression Test and prove it fails before the fix when feasible.
6. Fix in the Issue Worktree, verify the original failure, then run layered related tests.
7. Self Review → PR → CI → Reviewer → Merge → applicable promotion and verification.

## Gate

The Bug is not complete until the root cause is recorded, the regression is protected, and applicable DoD evidence passes.

## Failure

An unreproduced failure remains `BLOCKED` with evidence. Test, CI, Review, deployment, or verification failure enters Troubleshooting; product or architecture ambiguity enters `ASK_HUMAN`.
