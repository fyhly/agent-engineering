---
name: troubleshooting
description: Diagnose and resolve development, test, CI, review, deployment, or environment failures through evidence, reproduction, one hypothesis at a time, regression tests, and a bounded attempt budget.
---

# Troubleshooting

## Inputs

- Exact failing command, relevant output, environment, Issue Worktree, and source commit.
- Issue/Plan/Test Plan, recent changes, dependencies, and prior hypothesis or fix attempts.

## Preconditions

- Read `.agents/workflows/troubleshooting.md` and `.agents/policies/debugging.md` and `testing.md`.
- Preserve original evidence before editing and confirm all fixes occur in the authorized Issue Worktree.
- Count prior meaningful hypotheses or fix attempts for the suspected root cause.

## Steps

1. Capture the exact failure and first actionable error; reproduce it and reduce it to the smallest reliable scope.
2. Classify the failure and inspect environment, dependencies, related code, and recent changes before forming a hypothesis.
3. State one falsifiable root-cause hypothesis and one minimal experiment; run only that experiment and record the result.
4. Repeat without exceeding three meaningful hypotheses or fix attempts for the same suspected root cause.
5. Once root cause is supported, add an applicable Bug/Incident Regression Test and show it fails before the fix when feasible.
6. Apply the smallest in-scope fix, verify the original failure first, then invoke `testing/test-execution` for required layered regression checks.
7. Record remaining risk and return control to Developer/Tester only after verification passes.

## Structured Output

Return one mapping with:

```yaml
status: RESOLVED | NEEDS_DECISION | BLOCKED
classification: string
failing_command: string
first_actionable_error: string
reproduction: [string]
hypotheses:
  - {attempt: integer, hypothesis: string, experiment: string, evidence: [string], result: string}
root_cause: string
regression_test:
  path: string
  failed_before_fix: boolean
  evidence: [string]
fix_paths: [string]
verification: [{command: string, result: string, evidence: [string]}]
remaining_risk: [string]
```

## Failure and ASK_HUMAN

- Return `BLOCKED` when the failure or required environment cannot be reproduced or inspected; include missing evidence and the next safe action.
- After three meaningful hypotheses or fix attempts, return `NEEDS_DECISION` and enter `ASK_HUMAN` with evidence, exclusions, attempts, likely cause, recommendation, and implementation impact.
- Enter `ASK_HUMAN` earlier for product ambiguity, Scope expansion, major Contract/architecture change, or production-risk trade-offs.

## Boundaries

- Do not edit `repos/`, make unrelated simultaneous fixes, or change public behavior outside the Issue authority.
- Do not delete/skip tests, weaken assertions, hide errors, swallow exceptions, accept snapshots, or inflate timeouts.
- Do not fabricate reproduction, root cause, external evidence, or a pre-fix Regression Test result.
- Do not deploy, roll back, or operate production unless a separate authorized Workflow invokes those actions.
