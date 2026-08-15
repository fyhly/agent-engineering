---
name: git-worktree
description: Create, inspect, or safely clean up an Issue-owned service Git Worktree. Use when an approved Issue needs its independent Branch and issue-scoped development area, or when that exact Worktree must be inspected or removed without force.
---

# Git Worktree Skill

Create, inspect, and safely clean up the Issue-owned Git Worktree for one service.

## Runtime

The executable implementation supports CPython 3.9 or newer and uses only the Python standard library. This is an implementation compatibility statement, not a Workspace architecture constraint.

## Interface

```text
python3 scripts/worktree.py create \
  --workspace <absolute-workspace> \
  --work-item <REQ|BUG|INC|TECH|MAINT-id> \
  --issue <issue-id> \
  --service <service> \
  --base-ref <commit-or-ref>

python3 scripts/worktree.py inspect \
  --workspace <absolute-workspace> \
  --work-item <id> --issue <id> --service <service>

python3 scripts/worktree.py cleanup \
  --workspace <absolute-workspace> \
  --work-item <id> --issue <id> --service <service>
```

The target and Branch are derived, never supplied as arbitrary paths:

```text
worktrees/<work-item>/<issue>-<service>/

REQ   -> feature/<work-item>-<issue>-<service>
BUG   -> fix/<work-item>-<issue>-<service>
INC   -> hotfix/<work-item>-<issue>-<service>
TECH  -> refactor/<work-item>-<issue>-<service>
MAINT -> chore/<work-item>-<issue>-<service>
```

Every invocation writes exactly one JSON result to stdout. Exit codes are `0 PASS`, `2 INVALID_INPUT`, `3 MISSING_PREREQUISITE`, `4 POLICY_OR_STATE_CONFLICT`, `5 LOCAL_OPERATION_FAILED`, `20 NOT_CONFIGURED`, `21 BLOCKED`, and `22 REAL_EXTERNAL_CALL_FAILED`.

## Safety and idempotency

- The source must be an independent repository at `repos/<service>`; the Skill never edits service files there.
- Identifiers, refs, resolved roots, registered Worktree metadata, Branch, top-level path, and common Git directory are verified.
- Repeating `create` for the same valid Worktree returns `PASS/ALREADY_EXISTS`.
- `cleanup` accepts no arbitrary path and offers no force option. It refuses locked or dirty Worktrees, including staged, unstaged, untracked, and ignored files.
- Cleanup only calls non-force `git worktree remove`; it never deletes a Branch, runs `git clean`, prunes globally, or removes files directly.
- Repeating cleanup after successful removal returns `PASS/ALREADY_ABSENT`. Inconsistent stale registration is preserved for diagnosis and returns a conflict.

## Boundaries

This Skill does not create Issues or Plans, choose a base ref, push a Branch, create a PR, delete a Branch, or bypass a failed safety check.
