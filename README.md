# Agent Engineering Workspace

This repository is the human entry point for a Codex / Agent engineering workspace. It keeps independent service repositories visible from one root while preserving each service's Git history, CI/CD, and ownership boundaries.

## Core areas

| Path | Purpose |
|---|---|
| `.agents/` | Workflows, policies, roles, templates, and executable skills |
| `docs/` | System knowledge, architecture, design, decisions, testing, and operations |
| `work/` | Work Item context, Issues, Plans, decisions, status, and release evidence |
| `repos/` | Independent service repositories used as clean baseline views |
| `worktrees/` | Issue-scoped writable Git worktrees |

Read `AGENTS.md` and `docs/architecture/agent-engineering-workspace.md` before starting work. Normal development follows `Issue → Plan → Branch → Worktree → PR`; a Work Item may contain multiple Issues for the same service.

This Bootstrap repository does not contain an independent Agent platform. Codex / Agent executes the rules in this workspace. External providers that are not configured must report `NOT_CONFIGURED` or `BLOCKED`, never a fabricated success.
