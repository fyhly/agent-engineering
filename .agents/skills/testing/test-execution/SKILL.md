---
name: test-execution
description: Discover and run a service's real project-native build, lint, and test commands with structured evidence. Use for local Issue verification or an applicable test level; never guess commands, skip failures, or weaken tests.
---

# Test Execution

## Inputs

- Work Item and Issue IDs, service, Issue Worktree, Plan/Test Plan, and requested verification scope.
- Optional known command with its documented source and required environment information.

## Preconditions

- Read `.agents/workflows/development.md` and `.agents/policies/testing.md`; use `.agents/workflows/troubleshooting.md` on failure.
- Read applicable service `AGENTS.md`, README, build manifests, task files, and CI configuration before selecting commands.
- Confirm required dependencies and environment are available; do not treat a missing provider as PASS.

## Steps

1. Discover commands from existing project instructions, build files, package scripts, or CI; record the source for each command.
2. Map the Issue Test Plan to applicable Build, Lint, Unit, Service Integration, Contract, Cross-Service Integration, E2E, Regression, and Scenario checks.
3. Run the smallest relevant check first from the Issue Worktree, then expand by layer only as required by the Plan and Policy.
4. Capture each exact command, working directory, test level, exit code, relevant output, and produced evidence.
5. On failure, preserve the first actionable error and hand off to `diagnostics/troubleshooting`; do not alter tests to continue.
6. Record `NOT_APPLICABLE` only with the checked scope and explicit reason.

## Structured Output

Return one mapping with:

```yaml
status: PASS | FAIL | BLOCKED | NOT_APPLICABLE
work_item_id: string
issue_id: string
service: string
worktree: string
source_commit: string
commands:
  - {level: string, command: string, source: string, exit_code: integer,
     result: PASS | FAIL, evidence: [string]}
first_failure:
  command: string
  error: string
not_applicable: [{level: string, reason: string}]
next_action: string
```

## Failure and ASK_HUMAN

- Return `BLOCKED` when no authoritative command can be found or required dependencies, credentials, services, or environments are unavailable.
- Return `FAIL` for any genuine failing command and route it to Troubleshooting with exact evidence.
- Enter `ASK_HUMAN` when expected behavior or Acceptance Criteria are ambiguous, not merely because a test failed.

## Boundaries

- Do not invent or wrap service commands, accept snapshots, rewrite source/tests, install dependencies, or change environment configuration without authorization.
- Never delete or skip failures, weaken assertions, hide errors, swallow exceptions, or inflate timeouts to obtain PASS.
- Do not report external or unavailable checks as executed.
- Permit only ordinary ignored test/build artifacts; report unexpected tracked-file changes as failure evidence.
