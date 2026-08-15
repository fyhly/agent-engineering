# Troubleshooting Workflow

## Contract

| Field | Value |
|---|---|
| Inputs | Exact failing command, relevant output, Worktree/commit, environment, recent changes, and attempt history |
| Roles | Debugger with Developer/Tester; Architect for architecture causes |
| Policies | Debugging, Testing, Decision-Making |
| Templates | Bug/Incident and Plan when failure creates or changes a Work Item; otherwise existing Issue evidence |
| Outputs | Stable reproduction, classification, tested hypotheses, root cause, Regression Test, fix verification, or decision request |

## Flow

```text
DETECTED → COLLECTING_EVIDENCE → REPRODUCING → CLASSIFYING
→ FORMING_HYPOTHESIS → VALIDATING_HYPOTHESIS → ROOT_CAUSE_FOUND
→ CREATING_REGRESSION_TEST (when applicable) → FIXING
→ VERIFYING → REGRESSION_TESTING → RESOLVED
```

Capture the failing command, relevant error, and first actionable failure. Reproduce and minimize it, classify it, and validate one main hypothesis at a time. A Bug/Incident Regression Test should fail before the fix. Verify the original failure first, then expand validation by layer.

Never delete/skip tests, weaken assertions, hide errors, swallow exceptions, or inflate timeouts to manufacture green results. After three meaningful hypotheses or fix attempts for the same root cause, return `NEEDS_DECISION` with evidence, exclusions, attempts, likely cause, and recommendation.

## Gate

Resolution requires the original failure to pass and all applicable related validation to remain green, with evidence tied to the final commit or environment state.

## Failure

An invalidated hypothesis returns to evidence/reproduction. Exhausted budget, missing authority, or an unsafe fix enters `NEEDS_DECISION/ASK_HUMAN` with the required decision context.
