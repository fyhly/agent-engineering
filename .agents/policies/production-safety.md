# Production Safety Policy

- Production requires `STAGING_READY` and explicit human approval.
- Approval binds the exact Release Manifest, Source Commits, Artifact Digests, migrations, and rollout order; any change invalidates approval.
- Production deployment success is not Work Item completion: Health, Smoke, Metrics/Error, business verification, and stability evidence are required.
- Current policy defines no Emergency Release shortcut; Incidents follow normal safety gates.
- Missing providers, credentials, approval, or evidence produce `NOT_CONFIGURED` or `BLOCKED`, never PASS.
- Never expose secrets or production-sensitive data in repository artifacts or logs.
