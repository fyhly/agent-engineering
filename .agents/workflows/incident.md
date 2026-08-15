# Incident Workflow

## Contract

| Field | Value |
|---|---|
| Inputs | Detection signal, production impact, timeline, environment evidence, and known changes |
| Roles | Analyst / Debugger for response → Architect / Planner for repair → Developer / Tester → Reviewer |
| Policies | Production Safety, Debugging, Testing, Deployment, Rollback, Environment Gates |
| Templates | Incident, Issue, Plan, Decision, Postmortem, Release |
| Outputs | Triage, mitigation and stability evidence, root cause, permanent fix, release verification, and applicable Postmortem |

## Flow

```text
Detection → Triage → Impact Assessment → Investigation
→ Mitigation (when needed) → Stable → Root Cause Analysis
→ Fix Plan → Code + Regression Test → PR → CI → Review → Merge
→ Release → Production Verification → Resolved → Postmortem (severe)
```

Mitigation restores service; it does not replace permanent repair. There is no Emergency Release shortcut: existing Testing, CI, Review, environment gates, and Production Approval remain mandatory.

The Incident's `postmortem.md` is the review body. `docs/postmortems/` may contain only long-lived cross-Incident knowledge or links, not a copied body. Follow-up work maps to one of the existing five Work Item types.

## Gate

Service stability is proven before Root Cause work; Resolution requires permanent-fix and production evidence. Severe Incidents require the applicable Postmortem before Work Item Done.

## Failure

Unsafe mitigation, missing authority, or unavailable production evidence is `BLOCKED/ASK_HUMAN`. Any technical or Gate failure enters Troubleshooting; no failure enables an Emergency bypass.
