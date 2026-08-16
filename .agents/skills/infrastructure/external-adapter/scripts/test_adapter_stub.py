"""Contract tests for the no-provider external adapter Stub."""

import json
import subprocess
import sys
import unittest
from pathlib import Path


SCRIPT = Path(__file__).with_name("adapter_stub.py")
COMMIT = "a" * 40
DIGEST = "sha256:" + "b" * 64
START = "2026-08-15T10:00:00+08:00"
END = "2026-08-15T11:00:00+08:00"


COMPLETE_REQUESTS = {
    "pr-create": [
        "--provider", "github", "--repository", "team/service", "--work-item", "REQ-001",
        "--issue", "ISSUE-001", "--head", "feature/REQ-001", "--base", "main",
        "--commit", COMMIT,
        "--evidence", "local-gate=LOCAL-1", "--evidence", "self-review=REVIEW-1",
    ],
    "ci-status": [
        "--provider", "github", "--repository", "team/service", "--commit", COMMIT,
        "--pr-id", "PR-1", "--ci-run-id", "CI-1",
    ],
    "artifact-build": [
        "--provider", "builder", "--repository", "team/service", "--service", "service",
        "--default-branch", "main", "--commit", COMMIT, "--evidence", "merged=MERGE-1",
        "--evidence", "ci-pass=CI-1", "--evidence", "review-pass=REVIEW-1",
    ],
    "deploy": [
        "--provider", "delivery", "--service", "service", "--work-item", "REQ-001",
        "--commit", COMMIT,
        "--environment", "daily", "--artifact-digest", DIGEST,
        "--release-manifest", "release/manifest.yaml", "--evidence", "artifact-recorded=ART-1",
        "--evidence", "local-gate=LOCAL-1",
    ],
    "verify": [
        "--provider", "delivery", "--service", "service", "--work-item", "REQ-001",
        "--commit", COMMIT, "--environment", "staging", "--artifact-digest", DIGEST,
        "--deployment-id", "DEPLOY-1", "--release-manifest", "release/manifest.yaml",
    ],
    "rollback": [
        "--provider", "delivery", "--service", "service", "--environment", "staging",
        "--artifact-digest", DIGEST, "--deployment-id", "DEPLOY-1",
        "--release-manifest", "release/manifest.yaml", "--reason", "verification-failed",
        "--evidence", "rollback-plan=ROLLBACK-1",
    ],
    "production-check": [
        "--provider", "delivery", "--service", "service", "--environment", "production",
        "--artifact-digest", DIGEST, "--deployment-id", "DEPLOY-1", "--approval-id", "APPROVAL-1",
        "--release-manifest", "release/manifest.yaml",
        "--evidence", "production-deploy=DEPLOY-1", "--evidence", "staging-gate=STAGING-1",
    ],
    "log-query": [
        "--provider", "logs", "--service", "service", "--environment", "production",
        "--query", "level:error", "--start-time", START, "--end-time", END,
    ],
    "metrics-query": [
        "--provider", "metrics", "--service", "service", "--environment", "production",
        "--query", "rate(errors)", "--start-time", START, "--end-time", END,
    ],
    "trace-query": [
        "--provider", "tracing", "--service", "service", "--environment", "production",
        "--trace-id", "trace-123", "--start-time", START, "--end-time", END,
    ],
    "db-query": [
        "--provider", "database", "--service", "service", "--environment", "production",
        "--database", "orders", "--query", "SELECT-count", "--evidence",
        "read-only-query=DB-APPROVAL-1",
    ],
}


class AdapterStubTest(unittest.TestCase):
    def run_stub(self, operation, arguments):
        completed = subprocess.run(
            [sys.executable, "-B", str(SCRIPT), operation] + list(arguments),
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            check=False,
        )
        lines = completed.stdout.splitlines()
        self.assertEqual(1, len(lines), completed.stdout)
        self.assertEqual("", completed.stderr)
        result = json.loads(lines[0])
        self.assertEqual("infrastructure/external-adapter", result["skill"])
        self.assertNotEqual("PASS", result["status"])
        self.assertNotEqual(0, completed.returncode)
        return completed, result

    def test_every_complete_operation_is_not_configured(self):
        self.assertEqual(set(COMPLETE_REQUESTS), {
            "pr-create", "ci-status", "artifact-build", "deploy", "verify", "rollback",
            "production-check", "log-query", "metrics-query", "trace-query", "db-query",
        })
        for operation, arguments in COMPLETE_REQUESTS.items():
            with self.subTest(operation=operation):
                completed, result = self.run_stub(operation, arguments)
                self.assertEqual(20, completed.returncode)
                self.assertEqual("NOT_CONFIGURED", result["status"])
                self.assertEqual("ADAPTER_NOT_CONFIGURED", result["code"])
                for argument in arguments:
                    if "=" in argument:
                        self.assertNotIn(argument.split("=", 1)[1], completed.stdout)

    def test_every_complete_operation_without_provider_is_not_configured(self):
        for operation, arguments in COMPLETE_REQUESTS.items():
            with self.subTest(operation=operation):
                provider_index = arguments.index("--provider")
                incomplete = arguments[:provider_index] + arguments[provider_index + 2:]
                completed, result = self.run_stub(operation, incomplete)
                self.assertEqual(20, completed.returncode)
                self.assertEqual("NOT_CONFIGURED", result["status"])
                self.assertIsNone(result["data"]["provider"])

    def test_every_operation_blocks_when_a_safety_input_is_missing(self):
        required_flag = {
            "pr-create": "--repository",
            "ci-status": "--commit",
            "artifact-build": "--commit",
            "deploy": "--artifact-digest",
            "verify": "--deployment-id",
            "rollback": "--reason",
            "production-check": "--release-manifest",
            "log-query": "--query",
            "metrics-query": "--start-time",
            "trace-query": "--trace-id",
            "db-query": "--database",
        }
        for operation, arguments in COMPLETE_REQUESTS.items():
            with self.subTest(operation=operation):
                index = arguments.index(required_flag[operation])
                incomplete = arguments[:index] + arguments[index + 2:]
                completed, result = self.run_stub(operation, incomplete)
                self.assertEqual(21, completed.returncode)
                self.assertEqual("BLOCKED", result["status"])
                self.assertIn(required_flag[operation], result["data"]["missing"])

    def test_missing_provider_takes_truthful_precedence_over_unknown_external_state(self):
        completed, result = self.run_stub(
            "ci-status",
            ["--repository", "team/service", "--commit", COMMIT],
        )
        self.assertEqual(20, completed.returncode)
        self.assertEqual("NOT_CONFIGURED", result["status"])
        self.assertEqual("ADAPTER_NOT_CONFIGURED", result["code"])

    def test_production_deploy_requires_digest_gate_and_approval(self):
        arguments = [
            "--provider", "delivery", "--service", "service", "--work-item", "REQ-001",
            "--commit", COMMIT, "--environment", "production", "--artifact-digest", DIGEST,
            "--release-manifest", "release/manifest.yaml", "--evidence", "artifact-recorded=ART-1",
        ]
        completed, result = self.run_stub("deploy", arguments)
        self.assertEqual(21, completed.returncode)
        self.assertEqual(
            ["--approval-id", "evidence:staging-gate"],
            result["data"]["missing"],
        )

        complete = arguments + [
            "--approval-id", "APPROVAL-1", "--evidence", "staging-gate=STAGING-1",
        ]
        completed, result = self.run_stub("deploy", complete)
        self.assertEqual(20, completed.returncode)
        self.assertEqual("NOT_CONFIGURED", result["status"])

        invalid = complete.copy()
        digest_index = invalid.index("--artifact-digest") + 1
        invalid[digest_index] = "sha256:not-a-digest"
        completed, result = self.run_stub("deploy", invalid)
        self.assertEqual(2, completed.returncode)
        self.assertEqual("INVALID_FORMAT", result["code"])

    def test_delivery_operations_require_release_identity(self):
        required_flags = {
            "deploy": ("--commit",),
            "verify": ("--work-item", "--commit", "--release-manifest"),
        }
        for operation, flags in required_flags.items():
            for flag in flags:
                with self.subTest(operation=operation, missing=flag):
                    arguments = COMPLETE_REQUESTS[operation]
                    index = arguments.index(flag)
                    incomplete = arguments[:index] + arguments[index + 2:]
                    completed, result = self.run_stub(operation, incomplete)
                    self.assertEqual(21, completed.returncode)
                    self.assertEqual("BLOCKED", result["status"])
                    self.assertIn(flag, result["data"]["missing"])

    def test_gate_evidence_and_database_authorization_are_required(self):
        cases = (
            ("pr-create", "local-gate"),
            ("artifact-build", "merged"),
            ("db-query", "read-only-query"),
        )
        for operation, missing_name in cases:
            with self.subTest(operation=operation):
                arguments = COMPLETE_REQUESTS[operation]
                marker = "--evidence"
                index = next(
                    i for i, value in enumerate(arguments)
                    if value == marker and arguments[i + 1].startswith(missing_name + "=")
                )
                incomplete = arguments[:index] + arguments[index + 2:]
                completed, result = self.run_stub(operation, incomplete)
                self.assertEqual(21, completed.returncode)
                self.assertIn("evidence:{}".format(missing_name), result["data"]["missing"])

    def test_invalid_arguments_are_json_and_never_echo_secret(self):
        completed, result = self.run_stub("pr-create", ["--token", "super-secret"])
        self.assertEqual(2, completed.returncode)
        self.assertEqual("FAIL", result["status"])
        self.assertEqual("INVALID_ARGUMENT", result["code"])
        self.assertNotIn("super-secret", completed.stdout)

    def test_invalid_commit_time_range_and_duplicate_evidence_fail(self):
        cases = (
            ("ci-status", ["--provider", "github", "--repository", "team/service",
                           "--commit", "short", "--pr-id", "PR-1", "--ci-run-id", "CI-1"]),
            ("log-query", ["--provider", "logs", "--service", "service",
                           "--environment", "production", "--query", "error",
                           "--start-time", END, "--end-time", START]),
            ("db-query", COMPLETE_REQUESTS["db-query"] +
             ["--evidence", "read-only-query=SECOND"]),
        )
        for operation, arguments in cases:
            with self.subTest(operation=operation):
                completed, result = self.run_stub(operation, arguments)
                self.assertEqual(2, completed.returncode)
                self.assertEqual("INVALID_FORMAT", result["code"])


if __name__ == "__main__":
    unittest.main()
