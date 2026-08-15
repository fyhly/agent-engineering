# Agent Protocol

The protocol has five boundaries:

```text
Role follows Workflow
→ Policy authorizes and gates the step
→ Skill performs the action
→ Template shapes the artifact
```

- `workflows/`: ordered state transitions and failure paths.
- `policies/`: mandatory rules, prohibitions, DoR, DoD, and environment gates.
- `roles/`: responsibility, authority, outputs, and handoff conditions.
- `templates/`: canonical shapes for Agent-created engineering artifacts.
- `skills/`: self-contained execution procedures and, only when needed, scripts.

Load only the files relevant to the current stage, but never omit an applicable mandatory policy.
