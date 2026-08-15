---
name: conformance-review
description: Run a read-only structural Architecture Conformance Review of an Agent Engineering Workspace. Use before completing Workspace Bootstrap or after changing its protocols, knowledge layout, Work Item structure, runtime Git model, or Skills.
---

# Architecture Conformance Review Skill

Run a read-only structural audit of an Agent Engineering Workspace.

## Interface

```text
python3 scripts/check.py check --workspace <absolute-workspace>
```

The command writes one JSON object to stdout. `PASS/0` means every automated check passed; `FAIL/4` contains blocking findings. Invalid input returns `2`, and an unexpected local inspection failure returns `5`.

## Checks

- Required Workspace areas and protocol files exist; forbidden top-level directories and `.agents/contracts/` do not.
- Only the five approved Work Item type directories exist.
- Issue, Plan, and Release directories are owned by a concrete parent Work Item; Issue and Plan filenames correspond.
- `repos/` remains an ignored collection of independent Git repositories, not Workspace gitlinks or Submodules.
- runtime Worktree paths are Issue-centric, and old service-only paths are rejected.
- executable Skill code is under the owning Skill's `scripts/` directory.
- the confirmed Documentation Maintenance, Incident, Bootstrap, and Build Once architecture statements remain present.

## Boundary

The checker does not edit files, repair violations, infer external-system success, or replace human review of product semantics. It reports automated evidence for the Architecture Conformance Review.
