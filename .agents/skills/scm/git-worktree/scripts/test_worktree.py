import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SCRIPT = Path(__file__).with_name("worktree.py")


def git(cwd, *args, check=True):
    return subprocess.run(
        ["git", "-C", os.fspath(cwd), *args],
        check=check,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )


class WorktreeSkillTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name) / "workspace"
        self.root.mkdir()
        (self.root / "repos").mkdir()
        (self.root / "worktrees").mkdir()
        self.remote = Path(self.temp.name) / "remote.git"
        subprocess.run(
            ["git", "init", "--bare", "--initial-branch=main", os.fspath(self.remote)],
            check=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
        )
        self.repo = self.root / "repos" / "orders"
        subprocess.run(
            ["git", "clone", os.fspath(self.remote), os.fspath(self.repo)],
            check=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
        )
        git(self.repo, "config", "user.email", "agent@example.invalid")
        git(self.repo, "config", "user.name", "Agent Test")
        (self.repo / "README.md").write_text("orders\n", encoding="utf-8")
        (self.repo / ".gitignore").write_text("ignored.tmp\n", encoding="utf-8")
        git(self.repo, "add", "README.md", ".gitignore")
        git(self.repo, "commit", "-m", "initial")
        git(self.repo, "push", "-u", "origin", "main")

    def tearDown(self):
        self.temp.cleanup()

    def invoke(self, operation, issue="ISSUE-001", extra=None, work_item="REQ-001", service="orders"):
        command = [
            sys.executable,
            "-B",
            os.fspath(SCRIPT),
            operation,
            "--workspace",
            os.fspath(self.root),
            "--work-item",
            work_item,
            "--issue",
            issue,
            "--service",
            service,
        ]
        if operation == "create":
            command.extend(["--base-ref", "origin/main"])
        if extra:
            command.extend(extra)
        process = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        lines = process.stdout.splitlines()
        self.assertEqual(1, len(lines), process.stdout + process.stderr)
        return process.returncode, json.loads(lines[0])

    def create(self, issue="ISSUE-001"):
        code, result = self.invoke("create", issue)
        self.assertEqual(0, code, result)
        self.assertEqual("PASS", result["status"])
        return Path(result["data"]["worktree"])

    def test_create_inspect_and_idempotent_create(self):
        target = self.create()
        code, result = self.invoke("create")
        self.assertEqual(0, code)
        self.assertEqual("ALREADY_EXISTS", result["code"])
        code, result = self.invoke("inspect")
        self.assertEqual(0, code)
        self.assertEqual(target, Path(result["data"]["worktree"]))
        self.assertFalse(result["data"]["dirty"])
        self.assertEqual("feature/REQ-001-ISSUE-001-orders", git(target, "branch", "--show-current").stdout.strip())

    def test_same_service_two_issues_are_isolated_and_cleanup_is_idempotent(self):
        first = self.create("ISSUE-001")
        second = self.create("ISSUE-002")
        code, result = self.invoke("cleanup", "ISSUE-001")
        self.assertEqual(0, code, result)
        self.assertEqual("REMOVED", result["code"])
        self.assertFalse(first.exists())
        self.assertTrue(second.exists())
        self.assertEqual(0, git(self.repo, "show-ref", "--verify", "refs/heads/feature/REQ-001-ISSUE-001-orders").returncode)
        code, result = self.invoke("cleanup", "ISSUE-001")
        self.assertEqual(0, code)
        self.assertEqual("ALREADY_ABSENT", result["code"])

    def test_cleanup_refuses_all_dirty_classes(self):
        cases = ("unstaged", "staged", "untracked", "ignored")
        for index, kind in enumerate(cases, 1):
            issue = "ISSUE-10%d" % index
            target = self.create(issue)
            if kind == "unstaged":
                (target / "README.md").write_text("changed\n", encoding="utf-8")
            elif kind == "staged":
                (target / "staged.txt").write_text("staged\n", encoding="utf-8")
                git(target, "add", "staged.txt")
            elif kind == "untracked":
                (target / "untracked.txt").write_text("untracked\n", encoding="utf-8")
            else:
                (target / "ignored.tmp").write_text("ignored\n", encoding="utf-8")
            code, result = self.invoke("cleanup", issue)
            self.assertEqual(21, code, (kind, result))
            self.assertEqual("WORKTREE_DIRTY", result["code"])
            self.assertTrue(target.exists())

    def test_cleanup_refuses_locked_and_branch_mismatch(self):
        locked = self.create("ISSUE-201")
        git(self.repo, "worktree", "lock", os.fspath(locked))
        code, result = self.invoke("cleanup", "ISSUE-201")
        self.assertEqual(21, code)
        self.assertEqual("WORKTREE_LOCKED", result["code"])
        git(self.repo, "worktree", "unlock", os.fspath(locked))

        mismatch = self.create("ISSUE-202")
        git(mismatch, "checkout", "-b", "other-branch")
        code, result = self.invoke("cleanup", "ISSUE-202")
        self.assertEqual(21, code)
        self.assertEqual("WORKTREE_BRANCH_MISMATCH", result["code"])

    def test_cleanup_refuses_fake_and_stale_targets(self):
        fake = self.root / "worktrees" / "REQ-001" / "ISSUE-301-orders"
        fake.mkdir(parents=True)
        code, result = self.invoke("cleanup", "ISSUE-301")
        self.assertEqual(4, code)
        self.assertEqual("WORKTREE_NOT_REGISTERED", result["code"])

        stale = self.create("ISSUE-302")
        shutil.rmtree(stale)
        code, result = self.invoke("cleanup", "ISSUE-302")
        self.assertEqual(4, code)
        self.assertEqual("WORKTREE_STALE_REGISTRATION", result["code"])

    def test_path_safety_and_force_rejection(self):
        code, result = self.invoke("inspect", issue="../escape")
        self.assertEqual(2, code)
        self.assertEqual("WORKTREE_INVALID_ID", result["code"])

        code, result = self.invoke("cleanup", extra=["--force"])
        self.assertEqual(2, code)
        self.assertEqual("INVALID_INPUT", result["code"])

        target = self.root / "worktrees" / "REQ-001" / "ISSUE-001-orders"
        target.parent.mkdir()
        target.symlink_to(self.repo, target_is_directory=True)
        code, result = self.invoke("cleanup")
        self.assertEqual(4, code)
        self.assertIn(result["code"], ("WORKTREE_PATH_ESCAPE", "WORKTREE_REPOS_FORBIDDEN"))

    def test_git_metadata_symlinks_are_rejected(self):
        outside_git = Path(self.temp.name) / "outside-source-git"
        (self.repo / ".git").rename(outside_git)
        (self.repo / ".git").symlink_to(outside_git, target_is_directory=True)
        code, result = self.invoke("inspect")
        self.assertEqual(4, code)
        self.assertEqual("SOURCE_REPOSITORY_UNSAFE", result["code"])

    def test_worktree_git_marker_symlink_is_rejected(self):
        target = self.create("ISSUE-401")
        outside_marker = Path(self.temp.name) / "outside-worktree-git"
        (target / ".git").rename(outside_marker)
        (target / ".git").symlink_to(outside_marker)
        code, result = self.invoke("inspect", "ISSUE-401")
        self.assertEqual(4, code)
        self.assertEqual("WORKTREE_REPO_MISMATCH", result["code"])

    def test_create_refuses_dirty_source_and_invalid_type(self):
        (self.repo / "dirty.txt").write_text("dirty\n", encoding="utf-8")
        code, result = self.invoke("create")
        self.assertEqual(21, code)
        self.assertEqual("SOURCE_REPOSITORY_DIRTY", result["code"])
        (self.repo / "dirty.txt").unlink()
        code, result = self.invoke("create", work_item="OTHER-001")
        self.assertEqual(2, code)
        self.assertEqual("UNSUPPORTED_WORK_ITEM_TYPE", result["code"])
        code, result = self.invoke("create", issue="TASK-001")
        self.assertEqual(2, code)
        self.assertEqual("WORKTREE_INVALID_ID", result["code"])

    def test_branch_prefixes_cover_all_five_work_item_types(self):
        expected = {
            "REQ-010": "feature",
            "BUG-010": "fix",
            "INC-010": "hotfix",
            "TECH-010": "refactor",
            "MAINT-010": "chore",
        }
        for index, (work_item, prefix) in enumerate(expected.items(), 1):
            issue = "ISSUE-90%d" % index
            code, result = self.invoke("create", issue=issue, work_item=work_item)
            self.assertEqual(0, code, result)
            self.assertEqual(
                "%s/%s-%s-orders" % (prefix, work_item, issue),
                result["data"]["branch"],
            )


if __name__ == "__main__":
    unittest.main()
