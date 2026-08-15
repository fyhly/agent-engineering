---
name: git-commit
description: Create one intentional local Git commit for a validated Issue Worktree. Use after applicable tests and Self Review pass; never push, open a PR, merge, or bypass verification.
---

# Git Commit

## Inputs

- Work Item ID, Issue ID, service, Issue Worktree path, and intended change scope.
- Plan, changed paths, applicable test evidence, and proposed commit intent.

## Preconditions

- Read `.agents/workflows/development.md` and `.agents/policies/git.md`, `testing.md`, and `definition-of-ready.md`.
- Confirm the path is the Issue Worktree, the branch is not the target default branch, and no merge conflict is present.
- Require PASS evidence for applicable checks; accept `NOT_APPLICABLE` only with the reason required by Testing Policy.

## Steps

1. Inspect repository root, branch, status, unstaged diff, staged diff, and recent commit style.
2. Reject unrelated changes, secrets, generated noise, or files outside the Issue scope.
3. Stage only explicit intended paths and review the complete staged diff.
4. Create one logical Conventional Commit using the repository's existing conventions and traceable Work Item/Issue context.
5. Let configured commit hooks run; on failure, preserve the evidence and enter Troubleshooting instead of bypassing the hook.
6. Verify the new commit hash, subject, committed paths, branch, and remaining working-tree status.

## Structured Output

Return one mapping with:

```yaml
status: COMMITTED | NO_CHANGE | BLOCKED | FAILED
work_item_id: string
issue_id: string
service: string
worktree: string
branch: string
commit: string
subject: string
committed_paths: [string]
test_evidence: [string]
remaining_changes: [string]
```

## Failure and ASK_HUMAN

- Return `BLOCKED` for missing test evidence, wrong Worktree/branch, unrelated changes, unresolved conflicts, missing Git identity, or suspected secrets.
- Return `FAILED` with the exact Git or hook command and relevant output; route reproducible failures to Troubleshooting.
- Enter `ASK_HUMAN` when safe commit scope cannot be separated or the requested commit would expand the Issue.

## Boundaries

- Do not edit `repos/`, stage unrelated paths, commit secrets, use `--no-verify`, or manufacture test evidence.
- Do not push, force-push, fetch, rebase, amend, open or update a PR, merge, tag, or deploy.
- Do not run unknown service commands; consume test evidence produced by the project-aware testing flow.
- Do not create scripts, platforms, or additional Git abstractions.
