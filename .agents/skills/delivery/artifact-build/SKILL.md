---
name: artifact-build
description: Build or resolve one immutable deployable Artifact from the final Source Commit that entered a service target default Branch after PR, CI, Review, and Merge. Use once before Daily promotion.
---

# Artifact Build

## Operation

Use operation `artifact-build`.

```text
python3 .agents/skills/infrastructure/external-adapter/scripts/adapter_stub.py artifact-build \
  --provider <provider> --repository <repository> --service <service> \
  --default-branch <target-default-branch> --commit <merged-source-commit> \
  --evidence merged=<reference> --evidence ci-pass=<reference> \
  --evidence review-pass=<reference>
```

Read `.agents/skills/infrastructure/external-adapter/SKILL.md` and use only adapter-defined flags. Prefer resolving an existing immutable Artifact for the same Source Commit over rebuilding it.

## Required inputs and evidence

- Work Item, Issue, service, repository, target default Branch, and exact post-Merge Source Commit.
- PR ID/URL plus evidence references named `merged`, `ci-pass`, and `review-pass`, all bound to that Commit.
- Build definition/provider reference and expected Artifact coordinates.
- Release Manifest target and applicable source/build metadata.

## Safety prerequisites

- Verify the Source Commit actually entered the registered target default Branch; never build a PR head as the promotable release Artifact.
- Build once for that Source Commit and preserve immutable provenance. Never rebuild separately for Daily, Staging, or Production.
- Reject dirty source state, mutable tags without Digest, mismatched Commit evidence, or missing CI/Review/Merge evidence.
- Do not expose registry credentials or secrets.

## Output data and evidence

Return status, provider, service, target Branch, Source Commit, build ID, Artifact ID/URI, immutable Digest, build definition, timestamps, provenance/attestation, sanitized logs, and whether an existing Artifact was reused.

## Gate and failure

- Return `PASS` only when a real builder/registry supplies an immutable Artifact and Digest traceable to the exact merged Source Commit.
- Return `FAIL` for a real failed build, `BLOCKED` for provenance or prerequisite mismatch, and `NOT_CONFIGURED` for unavailable builder/registry configuration.
- A new Source Commit requires a new build and invalidates affected downstream evidence; environment promotion must retain the same Digest.
- Preserve the Stub JSON and exit code as evidence. It may return `NOT_CONFIGURED`, `BLOCKED`, or input-validation `FAIL`; it never returns PASS or a real Artifact/Digest.
