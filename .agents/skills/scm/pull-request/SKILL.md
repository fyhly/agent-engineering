---
name: pull-request
description: Create a service pull request for one Work Item Issue through the configured SCM provider. Use after local verification when a Branch must enter PR, CI, Review, and Merge.
---

# Pull Request

## Operation

Use operation `pr-create`.

Read `.agents/skills/infrastructure/external-adapter/SKILL.md`, then invoke the current executable Stub:

```text
python3 .agents/skills/infrastructure/external-adapter/scripts/adapter_stub.py pr-create \
  --provider <provider> --repository <repository> \
  --work-item <work-item> --issue <issue> \
  --head <source-branch> --base <target-default-branch> --commit <head-commit> \
  --evidence local-gate=<reference> --evidence self-review=<reference>
```

Use only adapter-defined flags. Do not invent provider flags or bypass the adapter.

## Required inputs and evidence

- Repository/service identity and configured SCM provider reference.
- Work Item ID, Issue ID, Issue Worktree, and the one-to-one Plan/Branch relationship.
- Source Branch, target default Branch, exact head Commit, title, and body.
- Local Gate and applicable Build/Lint/Test evidence bound to the head Commit.
- Evidence references named `local-gate` and `self-review`.

## Safety prerequisites

- Confirm development occurred in `worktrees/<work-item>/<issue>-<service>/`, not `repos/` or the default Branch.
- Confirm the PR links both Work Item and Issue and targets the registered default Branch.
- Reject a dirty, ambiguous, missing, or mismatched head Commit. Never force-push a shared default Branch.
- Redact credentials and tokens from commands, payloads, and evidence.

## Output data and evidence

Return status, operation/action, provider, repository, PR ID/URL/state, source and target Branches, exact head Commit, linked Work Item/Issue, timestamps, adapter exit code, and sanitized provider evidence.

## Gate and failure

- Return `PASS` only when a configured real provider confirms the requested PR state with an ID/URL and matching Commit.
- Return `NOT_CONFIGURED` when the provider or credentials are unavailable; return `BLOCKED` for missing or inconsistent prerequisites.
- Return `FAIL` for a real rejected provider operation. Do not infer success from a local Branch, prepared body, Mock, or Stub invocation.
- Preserve the Stub JSON and exit code as evidence. It returns `NOT_CONFIGURED` when no provider is configured, `BLOCKED` when prerequisites are missing, or `FAIL` for invalid input; it never returns PASS.
