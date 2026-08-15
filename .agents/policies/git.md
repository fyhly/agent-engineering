# Git Policy

## Repository model

- `repos/<service>/` is an independent Git Clone and clean baseline view, never a Submodule or Workspace gitlink.
- Work Item development never edits `repos/` directly.
- One Issue owns one Plan, Branch, Worktree, and PR. The same Work Item/service may have multiple independent Issues.
- Worktree path is `worktrees/<work-item-id>/<issue-id>-<service>/`.

## Branches and history

Use `feature/`, `fix/`, `hotfix/`, `refactor/`, or `chore/` based on Work Item type, followed by Work Item ID, Issue ID, and service. Use Conventional Commits, keep commits logical, link PRs to both IDs, do not force-push shared default branches, and prefer Revert for public-history repair.

CI and independent Review must pass before Merge. Record the final Source Commit that actually entered the target default branch.
