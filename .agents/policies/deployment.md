# Deployment Policy

```text
PR → CI → Review → Merge → target default-branch Source Commit
→ Build Once → immutable Artifact → Daily → Staging → Production
```

The Release Manifest must bind service, target branch, final Source Commit, Artifact ID, Digest, and order. Never rebuild independently per environment. A new Commit creates a new Artifact and invalidates inherited evidence as applicable.

External builder, registry, or deployment providers must return real IDs and evidence. Missing configuration is `NOT_CONFIGURED`; failures are FAIL/BLOCKED, never fabricated PASS.
