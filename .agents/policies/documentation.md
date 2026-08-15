# Documentation Policy

This file is the canonical routing policy for Documentation Maintenance.

| Content | Source of Truth |
|---|---|
| System facts | `docs/system/` |
| Overall architecture | `docs/architecture/` |
| Detailed design | `docs/design/` |
| Proposals under discussion | `docs/rfcs/` |
| Important accepted decisions | `docs/adr/` |
| Testing standards | `docs/testing/` |
| Operational procedures | `docs/runbooks/` |
| Work Item context | `work/<type>/<id>/` |
| Service-internal knowledge | `repos/<service>/docs/`, edited in that service's Issue Worktree |
| Incident review body | `work/incidents/<id>/postmortem.md` |

## Rules

Search before creating. Prefer updating the existing canonical document, then link to it; create a new document only after applicable locations were searched and no Source of Truth exists. Do not maintain duplicate Markdown bodies. A short audience-specific summary is allowed only when it adds distinct value and links to the canonical body.

Do not write directly to `repos/`, rewrite historical ADR decisions, copy an Incident Postmortem into `docs/postmortems/`, or move Work Item context into global docs. If `docs/system/` differs from code, verify `repos/`: fix proven factual drift, but escalate product, ownership, Contract, architecture, or unresolved source conflict to `ASK_HUMAN`.

Evidence must include search scope, chosen canonical path and reason, supporting code/Decision, changed paths, and consistency result. Unresolved conflict is `BLOCKED`, not a warning.
