import importlib.util
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SCRIPT = Path(__file__).with_name("check.py")
SPEC = importlib.util.spec_from_file_location("conformance_check", SCRIPT)
CHECK = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(CHECK)


class ConformanceReviewTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name) / "workspace"
        self.root.mkdir()
        for relative in CHECK.REQUIRED_DIRECTORIES:
            (self.root / relative).mkdir(parents=True, exist_ok=True)
        for relative in CHECK.REQUIRED_FILES:
            path = self.root / relative
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("# fixture\n", encoding="utf-8")
        (self.root / "AGENTS.md").write_text(
            "<issue-id>-<service>\n目标默认分支最终源代码提交\n"
            "文档维护\nwork/incidents/<id>/postmortem.md\n"
            "初始化（Bootstrap）\n紧急发布快捷流程\nGit 子模块\n",
            encoding="utf-8",
        )
        (self.root / ".gitignore").write_text(
            "/repos/*\n!/repos/README.md\n/worktrees/*\n!/worktrees/README.md\n",
            encoding="utf-8",
        )
        subprocess.run(
            ["git", "init", "--initial-branch=main", os.fspath(self.root)],
            check=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
        )

    def tearDown(self):
        self.temp.cleanup()

    def invoke(self):
        process = subprocess.run(
            [sys.executable, "-B", os.fspath(SCRIPT), "check", "--workspace", os.fspath(self.root)],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
        )
        lines = process.stdout.splitlines()
        self.assertEqual(1, len(lines), process.stdout + process.stderr)
        return process.returncode, json.loads(lines[0])

    def finding_checks(self, result):
        return {item["check"] for item in result["data"]["findings"]}

    def test_minimal_conforming_fixture_passes(self):
        code, result = self.invoke()
        self.assertEqual(0, code, result)
        self.assertEqual("PASS", result["status"])

    def test_generic_initialization_does_not_satisfy_bootstrap_semantics(self):
        agents = self.root / "AGENTS.md"
        agents.write_text(
            agents.read_text(encoding="utf-8").replace("初始化（Bootstrap）", "初始化"),
            encoding="utf-8",
        )
        code, result = self.invoke()
        self.assertEqual(4, code)
        self.assertIn("baseline_semantics", self.finding_checks(result))

    def test_forbidden_top_level_and_agents_contracts_fail(self):
        (self.root / "scripts").mkdir()
        (self.root / ".agents" / "contracts").mkdir()
        code, result = self.invoke()
        self.assertEqual(4, code)
        self.assertIn("forbidden_directory", self.finding_checks(result))

    def test_sixth_work_type_and_global_issue_fail(self):
        (self.root / "work" / "monitoring-improvement").mkdir()
        (self.root / "issues").mkdir()
        code, result = self.invoke()
        self.assertEqual(4, code)
        self.assertIn("work_item_type", self.finding_checks(result))
        self.assertIn("forbidden_directory", self.finding_checks(result))

    def test_orphan_issue_plan_pair_and_release_schema_fail(self):
        item = self.root / "work" / "requirements" / "REQ-001"
        (item / "issues").mkdir(parents=True)
        (item / "plans").mkdir()
        (item / "release").mkdir()
        (item / "issues" / "ISSUE-001-orders.md").write_text("issue\n", encoding="utf-8")
        code, result = self.invoke()
        self.assertEqual(4, code)
        checks = self.finding_checks(result)
        self.assertIn("issue_plan_pair", checks)
        self.assertIn("release_schema", checks)

    def test_old_service_only_worktree_path_fails(self):
        old = self.root / "worktrees" / "REQ-001" / "orders-service"
        old.mkdir(parents=True)
        code, result = self.invoke()
        self.assertEqual(4, code)
        self.assertIn("issue_worktree_path", self.finding_checks(result))

    def test_gitmodules_and_gitlink_fail(self):
        (self.root / ".gitmodules").write_text("[submodule]\n", encoding="utf-8")
        target = self.root / "linked"
        target.mkdir()
        subprocess.run(
            ["git", "-C", os.fspath(target), "init", "--initial-branch=main"],
            check=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
        )
        subprocess.run(["git", "-C", os.fspath(target), "config", "user.email", "agent@example.invalid"], check=True)
        subprocess.run(["git", "-C", os.fspath(target), "config", "user.name", "Agent Test"], check=True)
        (target / "x").write_text("x\n", encoding="utf-8")
        subprocess.run(["git", "-C", os.fspath(target), "add", "x"], check=True)
        subprocess.run(["git", "-C", os.fspath(target), "commit", "-m", "x"], check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        commit = subprocess.run(
            ["git", "-C", os.fspath(target), "rev-parse", "HEAD"],
            check=True,
            stdout=subprocess.PIPE,
            text=True,
        ).stdout.strip()
        subprocess.run(
            ["git", "-C", os.fspath(self.root), "update-index", "--add", "--cacheinfo", "160000,%s,linked" % commit],
            check=True,
        )
        code, result = self.invoke()
        self.assertEqual(4, code)
        checks = self.finding_checks(result)
        self.assertIn("submodule", checks)
        self.assertIn("gitlink", checks)

    def test_outer_git_cannot_track_runtime_repository_or_worktree_content(self):
        paths = (
            self.root / "repos" / "orders" / "app.py",
            self.root / "worktrees" / "REQ-001" / "ISSUE-001-orders" / "app.py",
        )
        for path in paths:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("tracked = True\n", encoding="utf-8")
            subprocess.run(
                ["git", "-C", os.fspath(self.root), "add", "-f", os.fspath(path.relative_to(self.root))],
                check=True,
            )
        code, result = self.invoke()
        self.assertEqual(4, code)
        tracked = {
            item["path"]
            for item in result["data"]["findings"]
            if item["check"] == "runtime_tracked"
        }
        self.assertEqual({path.relative_to(self.root).as_posix() for path in paths}, tracked)

    def test_empty_or_symlinked_git_directory_is_not_an_independent_repository(self):
        empty = self.root / "repos" / "empty"
        (empty / ".git").mkdir(parents=True)
        outside = Path(self.temp.name) / "outside-git"
        outside.mkdir()
        linked = self.root / "repos" / "linked-service"
        linked.mkdir()
        (linked / ".git").symlink_to(outside, target_is_directory=True)
        code, result = self.invoke()
        self.assertEqual(4, code)
        paths = {
            item["path"]
            for item in result["data"]["findings"]
            if item["check"] == "independent_repository"
        }
        self.assertIn("repos/empty", paths)
        self.assertIn("repos/linked-service", paths)

    def test_script_outside_skill_scripts_fails(self):
        bad = self.root / ".agents" / "skills" / "scm" / "bad.py"
        bad.parent.mkdir(parents=True, exist_ok=True)
        bad.write_text("print('bad')\n", encoding="utf-8")
        code, result = self.invoke()
        self.assertEqual(4, code)
        self.assertIn("skill_script_location", self.finding_checks(result))

    def test_non_utf8_protocol_file_returns_one_json_local_failure(self):
        (self.root / "AGENTS.md").write_bytes(b"\xff\xfe")
        code, result = self.invoke()
        self.assertEqual(5, code)
        self.assertEqual("FAIL", result["status"])
        self.assertEqual("LOCAL_OPERATION_FAILED", result["code"])


if __name__ == "__main__":
    unittest.main()
