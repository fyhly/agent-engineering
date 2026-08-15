"""Integration tests for repo_sync.py using only local Git repositories."""

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SCRIPT = Path(__file__).with_name("repo_sync.py")


def run_git(*arguments, cwd=None):
    environment = os.environ.copy()
    environment["GIT_CONFIG_NOSYSTEM"] = "1"
    environment["GIT_CONFIG_GLOBAL"] = os.devnull
    environment["GIT_TERMINAL_PROMPT"] = "0"
    completed = subprocess.run(
        ["git"] + list(arguments),
        cwd=str(cwd) if cwd else None,
        env=environment,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        check=False,
    )
    if completed.returncode != 0:
        raise AssertionError(
            "git {} failed: {}".format(" ".join(arguments), completed.stderr)
        )
    return completed.stdout.strip()


class RepoSyncTest(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        self.workspace = self.root / "workspace"
        (self.workspace / "repos").mkdir(parents=True)
        (self.workspace / "worktrees").mkdir()
        self.marker = self.workspace / "worktrees" / "unchanged.txt"
        self.marker.write_text("do not touch\n", encoding="utf-8")

    def create_remote(self, name="primary"):
        remote = self.root / "{}.git".format(name)
        seed = self.root / "{}-seed".format(name)
        run_git("init", "--bare", "--initial-branch=main", str(remote))
        run_git("init", "--initial-branch=main", str(seed))
        run_git("config", "user.name", "Repo Sync Test", cwd=seed)
        run_git("config", "user.email", "repo-sync@example.invalid", cwd=seed)
        (seed / "README.md").write_text("initial\n", encoding="utf-8")
        run_git("add", "README.md", cwd=seed)
        run_git("commit", "-m", "initial", cwd=seed)
        run_git("remote", "add", "origin", str(remote), cwd=seed)
        run_git("push", "-u", "origin", "main", cwd=seed)
        return remote, seed

    def run_cli(self, operation, service, repository, branch="main", extra=()):
        environment = os.environ.copy()
        environment["GIT_CONFIG_NOSYSTEM"] = "1"
        environment["GIT_CONFIG_GLOBAL"] = os.devnull
        environment["GIT_TERMINAL_PROMPT"] = "0"
        completed = subprocess.run(
            [
                sys.executable,
                "-B",
                str(SCRIPT),
                operation,
                "--workspace",
                str(self.workspace),
                "--service",
                service,
                "--repository",
                str(repository),
                "--default-branch",
                branch,
            ]
            + list(extra),
            env=environment,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            check=False,
        )
        lines = completed.stdout.splitlines()
        self.assertEqual(1, len(lines), completed.stdout)
        payload = json.loads(lines[0])
        self.assertEqual("scm/repo-sync", payload["skill"])
        self.assertEqual("do not touch\n", self.marker.read_text(encoding="utf-8"))
        return completed, payload

    def test_missing_arguments_return_one_json_error(self):
        completed = subprocess.run(
            [sys.executable, "-B", str(SCRIPT), "inspect"],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            check=False,
        )
        self.assertEqual(2, completed.returncode)
        self.assertEqual(1, len(completed.stdout.splitlines()))
        self.assertEqual("INVALID_ARGUMENT", json.loads(completed.stdout)["code"])

    def test_rejects_service_path_escape_and_invalid_branch(self):
        remote, _ = self.create_remote()
        completed, payload = self.run_cli("sync", "../escape", remote)
        self.assertEqual(2, completed.returncode)
        self.assertEqual("INVALID_SERVICE", payload["code"])
        self.assertFalse((self.workspace / "escape").exists())

        completed, payload = self.run_cli("sync", "order-service", remote, "bad..branch")
        self.assertEqual(2, completed.returncode)
        self.assertEqual("INVALID_DEFAULT_BRANCH", payload["code"])

    def test_clone_inspect_and_repeat_sync_are_safe_and_idempotent(self):
        remote, _ = self.create_remote()
        completed, payload = self.run_cli("sync", "order-service", remote)
        self.assertEqual(0, completed.returncode)
        self.assertEqual("cloned", payload["data"]["action"])
        self.assertTrue((self.workspace / "repos" / "order-service" / ".git").is_dir())

        completed, payload = self.run_cli("inspect", "order-service", remote)
        self.assertEqual(0, completed.returncode)
        self.assertEqual("inspected", payload["data"]["action"])
        self.assertTrue(payload["data"]["in_sync"])

        head = payload["data"]["head"]
        completed, payload = self.run_cli("sync", "order-service", remote)
        self.assertEqual(0, completed.returncode)
        self.assertEqual("unchanged", payload["data"]["action"])
        self.assertEqual(head, payload["data"]["head"])

    def test_sync_fetches_and_fast_forwards(self):
        remote, seed = self.create_remote()
        completed, _ = self.run_cli("sync", "order-service", remote)
        self.assertEqual(0, completed.returncode)

        (seed / "README.md").write_text("updated\n", encoding="utf-8")
        run_git("add", "README.md", cwd=seed)
        run_git("commit", "-m", "update", cwd=seed)
        run_git("push", "origin", "main", cwd=seed)
        expected = run_git("rev-parse", "HEAD", cwd=seed)

        completed, payload = self.run_cli("sync", "order-service", remote)
        self.assertEqual(0, completed.returncode)
        self.assertEqual("fast_forwarded", payload["data"]["action"])
        self.assertEqual(expected, payload["data"]["head"])

    def test_dirty_repository_is_refused_before_fetch(self):
        remote, _ = self.create_remote()
        completed, _ = self.run_cli("sync", "order-service", remote)
        self.assertEqual(0, completed.returncode)
        target = self.workspace / "repos" / "order-service"
        before = run_git("rev-parse", "HEAD", cwd=target)
        (target / "untracked.txt").write_text("local\n", encoding="utf-8")

        completed, payload = self.run_cli("sync", "order-service", remote)
        self.assertEqual(4, completed.returncode)
        self.assertEqual("BLOCKED", payload["status"])
        self.assertEqual("REPOSITORY_DIRTY", payload["code"])
        self.assertEqual(before, run_git("rev-parse", "HEAD", cwd=target))

    def test_remote_mismatch_is_refused_without_reconfiguration(self):
        first, _ = self.create_remote("first")
        second, _ = self.create_remote("second")
        completed, _ = self.run_cli("sync", "order-service", first)
        self.assertEqual(0, completed.returncode)

        completed, payload = self.run_cli("sync", "order-service", second)
        self.assertEqual(4, completed.returncode)
        self.assertEqual("REMOTE_MISMATCH", payload["code"])
        target = self.workspace / "repos" / "order-service"
        self.assertEqual(str(first), run_git("remote", "get-url", "origin", cwd=target))

    def test_git_directory_symlink_is_not_an_independent_repository(self):
        remote, _ = self.create_remote()
        completed, _ = self.run_cli("sync", "order-service", remote)
        self.assertEqual(0, completed.returncode)
        target = self.workspace / "repos" / "order-service"
        outside_git = self.root / "outside-service-git"
        (target / ".git").rename(outside_git)
        (target / ".git").symlink_to(outside_git, target_is_directory=True)

        completed, payload = self.run_cli("inspect", "order-service", remote)
        self.assertEqual(4, completed.returncode)
        self.assertEqual("REPOSITORY_NOT_INDEPENDENT", payload["code"])

    def test_missing_remote_tracking_branch_is_prerequisite_and_sync_repairs_it(self):
        remote, _ = self.create_remote()
        completed, _ = self.run_cli("sync", "order-service", remote)
        self.assertEqual(0, completed.returncode)
        target = self.workspace / "repos" / "order-service"
        run_git("update-ref", "-d", "refs/remotes/origin/main", cwd=target)

        completed, payload = self.run_cli("inspect", "order-service", remote)
        self.assertEqual(3, completed.returncode)
        self.assertEqual("BLOCKED", payload["status"])
        self.assertEqual("REMOTE_BRANCH_NOT_FOUND", payload["code"])

        completed, payload = self.run_cli("sync", "order-service", remote)
        self.assertEqual(0, completed.returncode)
        self.assertEqual("unchanged", payload["data"]["action"])
        self.assertTrue(payload["data"]["in_sync"])

    def test_real_git_failure_returns_exit_five(self):
        missing = self.root / "missing.git"
        completed, payload = self.run_cli("sync", "order-service", missing)
        self.assertEqual(5, completed.returncode)
        self.assertEqual("FAIL", payload["status"])
        self.assertEqual("GIT_CLONE_FAILED", payload["code"])
        self.assertNotIn(str(missing), completed.stdout)


if __name__ == "__main__":
    unittest.main()
