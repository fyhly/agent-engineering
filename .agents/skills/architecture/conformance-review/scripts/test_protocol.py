import json
import re
import subprocess
import sys
import unittest
from pathlib import Path


WORKSPACE = Path(__file__).resolve().parents[5]


class ProtocolReviewTest(unittest.TestCase):
    def read(self, relative):
        return (WORKSPACE / relative).read_text(encoding="utf-8")

    def test_every_workflow_has_complete_contract_and_failure_path(self):
        expected = {
            "bug.md",
            "development.md",
            "documentation.md",
            "incident.md",
            "intake.md",
            "maintenance.md",
            "planning.md",
            "promotion.md",
            "release.md",
            "requirement.md",
            "review.md",
            "tech-debt.md",
            "troubleshooting.md",
        }
        root = WORKSPACE / ".agents" / "workflows"
        self.assertEqual(expected, {path.name for path in root.glob("*.md")})
        for path in root.glob("*.md"):
            text = path.read_text(encoding="utf-8")
            with self.subTest(workflow=path.name):
                for heading in ("## Contract", "## Flow", "## Gate", "## Failure"):
                    self.assertIn(heading, text)
                for field in ("Inputs", "Roles", "Policies", "Templates", "Outputs"):
                    self.assertIn("| %s |" % field, text)

    def test_every_role_defines_handoff_and_forbidden_actions(self):
        expected = {
            "analyst.md",
            "architect.md",
            "debugger.md",
            "developer.md",
            "documenter.md",
            "planner.md",
            "reviewer.md",
            "tester.md",
        }
        root = WORKSPACE / ".agents" / "roles"
        self.assertEqual(expected, {path.name for path in root.glob("*.md")})
        for path in root.glob("*.md"):
            text = path.read_text(encoding="utf-8")
            with self.subTest(role=path.name):
                for heading in ("## Input", "## Responsibilities", "## Output and Handoff", "## Forbidden"):
                    self.assertIn(heading, text)

    def test_gate_states_and_not_applicable_reason_are_canonical(self):
        text = self.read(".agents/policies/environment-gates.md")
        for state in (
            "NOT_EVALUATED",
            "PASS",
            "FAIL",
            "BLOCKED",
            "NOT_CONFIGURED",
            "NOT_APPLICABLE",
        ):
            self.assertIn(state, text)
        self.assertIn("`NOT_APPLICABLE` requires reason", text)

    def test_documentation_router_and_conflict_rule_are_complete(self):
        text = self.read(".agents/policies/documentation.md")
        for route in (
            "docs/system/",
            "docs/architecture/",
            "docs/design/",
            "docs/rfcs/",
            "docs/adr/",
            "docs/testing/",
            "docs/runbooks/",
            "work/<type>/<id>/",
            "repos/<service>/docs/",
        ):
            self.assertIn(route, text)
        self.assertIn("Search before creating", text)
        self.assertIn("ASK_HUMAN", text)

    def test_issue_and_release_templates_encode_confirmed_model(self):
        issue = self.read(".agents/templates/issue.md")
        release = self.read(".agents/templates/release.md")
        self.assertIn("<issue-id>-<service>.md", issue)
        self.assertIn("<issue-id>-<service>/", issue)
        self.assertIn("same service", issue)
        self.assertIn("PR: `NOT_EVALUATED`", issue)
        self.assertNotIn("PR: `NOT_CONFIGURED`", issue)
        for field in ("target_branch", "source_commit", "artifact_id", "artifact_digest"):
            self.assertIn(field, release)
        for name in ("manifest.yaml", "rollout.md", "verification.md"):
            self.assertIn(name, release)

    def test_work_item_status_and_release_file_schemas_are_explicit(self):
        template_types = {
            "requirement.md": "requirement",
            "bug.md": "bug",
            "incident.md": "incident",
            "tech-debt.md": "tech-debt",
            "maintenance.md": "maintenance",
        }
        for filename, work_type in template_types.items():
            text = self.read(".agents/templates/" + filename)
            with self.subTest(template=filename):
                self.assertIn("`status.yaml` schema", text)
                self.assertIn("schema_version: 1", text)
                self.assertIn("type: " + work_type, text)
                self.assertIn("issues: {}", text)
                self.assertIn("gates:", text)
                self.assertIn("blockers: []", text)
        release = self.read(".agents/templates/release.md")
        for heading in (
            "## Scope and Artifact Provenance",
            "## Service Order",
            "## Rollback",
            "## Production Approval",
            "## Failures and Troubleshooting",
            "## Production Verification",
        ):
            self.assertIn(heading, release)

    def test_work_item_primary_templates_link_without_duplicate_analysis_bodies(self):
        forbidden_sections = {
            "requirement.md": ("## Goal", "## Scope", "## Acceptance Criteria"),
            "bug.md": ("## Evidence", "## Reproduction", "## Investigation\n"),
            "incident.md": ("## Investigation", "## Mitigation", "## Root Cause"),
            "tech-debt.md": ("## Evidence", "## Risks", "## Engineering Acceptance Criteria"),
            "maintenance.md": ("## Compatibility and Security Impact", "## Migration and Rollback"),
        }
        for filename, headings in forbidden_sections.items():
            text = self.read(".agents/templates/" + filename)
            with self.subTest(template=filename):
                for heading in headings:
                    self.assertNotIn(heading, text)
                self.assertIn("Source of Truth", text)

    def test_every_skill_has_triggering_frontmatter_matching_its_folder(self):
        root = WORKSPACE / ".agents" / "skills"
        skills = list(root.rglob("SKILL.md"))
        self.assertGreaterEqual(len(skills), 3)
        for path in skills:
            text = path.read_text(encoding="utf-8")
            match = re.match(r"^---\n(.*?)\n---\n", text, re.DOTALL)
            with self.subTest(skill=path.parent.relative_to(root).as_posix()):
                self.assertIsNotNone(match, "missing YAML frontmatter")
                fields = {}
                for line in match.group(1).splitlines():
                    key, separator, value = line.partition(":")
                    self.assertEqual(":", separator)
                    self.assertNotIn(key, fields)
                    fields[key] = value.strip()
                self.assertEqual({"name", "description"}, set(fields))
                self.assertEqual(path.parent.name, fields["name"])
                self.assertRegex(fields["name"], r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
                self.assertTrue(fields["description"])
                self.assertLessEqual(len(fields["description"]), 1024)
                self.assertNotIn("<", fields["description"])
                self.assertNotIn(">", fields["description"])

    def test_every_executable_preserves_single_json_stdout_on_invalid_help(self):
        executables = (
            ".agents/skills/scm/repo-sync/scripts/repo_sync.py",
            ".agents/skills/scm/git-worktree/scripts/worktree.py",
            ".agents/skills/architecture/conformance-review/scripts/check.py",
            ".agents/skills/infrastructure/external-adapter/scripts/adapter_stub.py",
        )
        for relative in executables:
            process = subprocess.run(
                [sys.executable, "-B", str(WORKSPACE / relative), "--help"],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
            )
            with self.subTest(executable=relative):
                self.assertEqual(2, process.returncode)
                self.assertEqual("", process.stderr)
                lines = process.stdout.splitlines()
                self.assertEqual(1, len(lines))
                self.assertEqual("FAIL", json.loads(lines[0])["status"])


if __name__ == "__main__":
    unittest.main()
