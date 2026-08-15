---
name: repo-sync
description: Inspect or safely synchronize one independent service baseline clone under the Workspace repos area. Use before code impact analysis or creating an Issue Worktree when the exact repository and default Branch are known.
---

# Repo Sync

Synchronize the clean baseline clone for one service under `repos/<service>/`.
This Skill never creates a Git Submodule and never reads from or writes to
`worktrees/`.

## Runtime

The bundled implementation requires CPython 3.9 or later and uses only the
Python standard library plus the system `git` executable. This is an
implementation compatibility requirement, not a Workspace architecture rule.

## Interface

Both operations require the expected repository and default branch so a wrong
remote or branch is rejected instead of silently adopted.

```bash
python3 .agents/skills/scm/repo-sync/scripts/repo_sync.py inspect \
  --workspace /absolute/workspace \
  --service order-service \
  --repository git@example.com:team/order-service.git \
  --default-branch main

python3 .agents/skills/scm/repo-sync/scripts/repo_sync.py sync \
  --workspace /absolute/workspace \
  --service order-service \
  --repository git@example.com:team/order-service.git \
  --default-branch main
```

`inspect` is read-only. It validates the independent repository, `origin`,
checked-out branch, and clean working tree, then reports whether local `HEAD`
matches the current remote-tracking ref.

`sync` behaves as follows:

1. Clone the requested default branch when `repos/<service>/` is absent.
2. Otherwise reject a dirty tree, remote mismatch, branch mismatch, local-only
   commits, or divergence.
3. Fetch `origin` and fast-forward to `origin/<default-branch>`.
4. Return `unchanged` when the clone already points at the fetched commit.

The Skill never resets history, force-updates a branch, removes local content,
or deletes a partially failed clone.

## Result contract

Every operation writes exactly one JSON object to stdout. Git output is
captured and credential-bearing repository input is redacted from failures.

```json
{
  "schema_version": 1,
  "skill": "scm/repo-sync",
  "operation": "sync",
  "status": "PASS",
  "code": "OK",
  "summary": "Repository synchronized.",
  "data": {
    "action": "unchanged",
    "service": "order-service",
    "path": "/workspace/repos/order-service",
    "default_branch": "main",
    "head": "<commit>",
    "remote_head": "<commit>",
    "ahead": 0,
    "behind": 0,
    "in_sync": true,
    "clean": true
  },
  "evidence": []
}
```

| Exit | Meaning |
|---:|---|
| `0` | Valid inspection or successful/idempotent synchronization |
| `2` | Invalid arguments, service identifier, or branch name |
| `3` | Workspace, `repos/`, repository, or remote branch is missing |
| `4` | Safety conflict: path escape, dirty tree, wrong remote/branch, or divergence |
| `5` | Git is unavailable or a real clone/fetch/fast-forward/validation command failed |

## Tests

Tests use temporary local repositories and never require network access:

```bash
python3 -B -m unittest discover \
  -s .agents/skills/scm/repo-sync/scripts \
  -p 'test_*.py'
```
