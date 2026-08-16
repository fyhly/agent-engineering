#!/usr/bin/env python3
"""Inspect or synchronize one independent service baseline repository."""

import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path


SKILL = "scm/repo-sync"
SERVICE_PATTERN = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]*\Z")


class RepoSyncError(Exception):
    def __init__(self, code, summary, exit_code, status="FAIL", data=None):
        super().__init__(summary)
        self.code = code
        self.summary = summary
        self.exit_code = exit_code
        self.status = status
        self.data = data or {}


class JsonArgumentParser(argparse.ArgumentParser):
    def error(self, message):
        raise RepoSyncError("INVALID_ARGUMENT", message, 2)


def result(operation, status, code, summary, data=None, evidence=None):
    return {
        "schema_version": 1,
        "skill": SKILL,
        "operation": operation,
        "status": status,
        "code": code,
        "summary": summary,
        "data": data or {},
        "evidence": evidence or [],
    }


def emit(payload):
    print(json.dumps(payload, sort_keys=True, separators=(",", ":")))


def redact(text, secrets):
    redacted = text or ""
    for secret in secrets:
        if secret:
            redacted = redacted.replace(secret, "<repository>")
    return redacted[-4000:]


def run_git(arguments, cwd=None):
    environment = os.environ.copy()
    environment["GIT_TERMINAL_PROMPT"] = "0"
    try:
        return subprocess.run(
            ["git"] + list(arguments),
            cwd=str(cwd) if cwd else None,
            env=environment,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            check=False,
        )
    except OSError as error:
        raise RepoSyncError(
            "GIT_UNAVAILABLE",
            "The git executable could not be started.",
            5,
            data={"error": str(error)},
        )


def require_git(arguments, code, summary, cwd=None, secrets=(), exit_code=5, status="FAIL"):
    completed = run_git(arguments, cwd=cwd)
    if completed.returncode != 0:
        raise RepoSyncError(
            code,
            summary,
            exit_code,
            status=status,
            data={
                "git_exit_code": completed.returncode,
                "stderr": redact(completed.stderr.strip(), secrets),
            },
        )
    return completed.stdout.strip()


def validate_inputs(arguments):
    if not SERVICE_PATTERN.fullmatch(arguments.service):
        raise RepoSyncError(
            "INVALID_SERVICE",
            "Service must be one safe path segment.",
            2,
        )
    if not arguments.repository or "\x00" in arguments.repository:
        raise RepoSyncError("INVALID_REPOSITORY", "Repository is required.", 2)

    branch_check = run_git(["check-ref-format", "--branch", arguments.default_branch])
    if branch_check.returncode != 0:
        raise RepoSyncError(
            "INVALID_DEFAULT_BRANCH",
            "Default branch is not a valid Git branch name.",
            2,
        )

    try:
        workspace = Path(arguments.workspace).expanduser().resolve(strict=True)
    except (OSError, RuntimeError) as error:
        raise RepoSyncError(
            "WORKSPACE_NOT_FOUND",
            "Workspace does not exist.",
            3,
            data={"error": str(error)},
        )
    if not workspace.is_dir():
        raise RepoSyncError("WORKSPACE_NOT_FOUND", "Workspace is not a directory.", 3)

    repos_path = workspace / "repos"
    if repos_path.is_symlink():
        raise RepoSyncError(
            "REPOS_PATH_ESCAPE",
            "The repos directory must not be a symbolic link.",
            4,
            status="BLOCKED",
        )
    try:
        repos_root = repos_path.resolve(strict=True)
    except (OSError, RuntimeError):
        raise RepoSyncError("REPOS_NOT_FOUND", "Workspace repos directory is missing.", 3)
    if not repos_root.is_dir() or repos_root.parent != workspace:
        raise RepoSyncError(
            "REPOS_PATH_ESCAPE",
            "The repos directory must be the direct workspace child.",
            4,
            status="BLOCKED",
        )

    target = repos_root / arguments.service
    if target.is_symlink():
        raise RepoSyncError(
            "REPOSITORY_PATH_ESCAPE",
            "Service repository must not be a symbolic link.",
            4,
            status="BLOCKED",
        )
    resolved_target = target.resolve(strict=False)
    if resolved_target.parent != repos_root:
        raise RepoSyncError(
            "REPOSITORY_PATH_ESCAPE",
            "Service repository escaped repos/.",
            4,
            status="BLOCKED",
        )
    return workspace, repos_root, target


def git_value(repo, arguments, code, summary, secrets=(), exit_code=5, status="FAIL"):
    return require_git(
        ["-C", str(repo)] + list(arguments),
        code,
        summary,
        secrets=secrets,
        exit_code=exit_code,
        status=status,
    )


def inspect_repository(target, repository, default_branch, allow_missing_remote_ref=False):
    if not target.exists():
        raise RepoSyncError("REPOSITORY_NOT_FOUND", "Service repository is missing.", 3)
    if not target.is_dir():
        raise RepoSyncError(
            "REPOSITORY_PATH_CONFLICT",
            "Service repository path is not a directory.",
            4,
            status="BLOCKED",
        )
    git_directory = target / ".git"
    if git_directory.is_symlink() or not git_directory.is_dir():
        raise RepoSyncError(
            "REPOSITORY_NOT_INDEPENDENT",
            "Service path is not an independent Git repository.",
            4,
            status="BLOCKED",
        )

    top_level = git_value(
        target,
        ["rev-parse", "--show-toplevel"],
        "GIT_VALIDATE_FAILED",
        "Could not validate the service repository.",
        (repository,),
    )
    try:
        resolved_top = Path(top_level).resolve(strict=True)
    except (OSError, RuntimeError):
        resolved_top = Path(top_level)
    if resolved_top != target.resolve(strict=True):
        raise RepoSyncError(
            "REPOSITORY_ROOT_MISMATCH",
            "Git top-level does not match repos/<service>.",
            4,
            status="BLOCKED",
        )
    common_directory = git_value(
        target,
        ["rev-parse", "--git-common-dir"],
        "GIT_VALIDATE_FAILED",
        "Could not validate the service Git directory.",
        (repository,),
    )
    common_path = Path(common_directory)
    if not common_path.is_absolute():
        common_path = target / common_path
    try:
        common_resolved = common_path.resolve(strict=True)
        git_resolved = git_directory.resolve(strict=True)
    except (OSError, RuntimeError):
        raise RepoSyncError(
            "REPOSITORY_NOT_INDEPENDENT",
            "Service Git common directory is invalid.",
            4,
            status="BLOCKED",
        )
    if common_resolved != git_resolved:
        raise RepoSyncError(
            "REPOSITORY_NOT_INDEPENDENT",
            "Service Git common directory escapes repos/<service>.",
            4,
            status="BLOCKED",
        )

    actual_remote = git_value(
        target,
        ["remote", "get-url", "origin"],
        "REMOTE_NOT_FOUND",
        "The origin remote is missing.",
        (repository,),
        exit_code=3,
        status="BLOCKED",
    )
    if actual_remote != repository:
        raise RepoSyncError(
            "REMOTE_MISMATCH",
            "The origin remote does not match the requested repository.",
            4,
            status="BLOCKED",
        )

    branch = git_value(
        target,
        ["symbolic-ref", "--quiet", "--short", "HEAD"],
        "DEFAULT_BRANCH_MISMATCH",
        "The service repository is detached or on the wrong branch.",
        (repository,),
        exit_code=4,
        status="BLOCKED",
    )
    if branch != default_branch:
        raise RepoSyncError(
            "DEFAULT_BRANCH_MISMATCH",
            "The service repository is not on the requested default branch.",
            4,
            status="BLOCKED",
        )

    dirty = git_value(
        target,
        ["status", "--porcelain=v1", "--untracked-files=all"],
        "GIT_STATUS_FAILED",
        "Could not inspect repository status.",
        (repository,),
    )
    if dirty:
        raise RepoSyncError(
            "REPOSITORY_DIRTY",
            "Service baseline repository has local changes.",
            4,
            status="BLOCKED",
        )

    remote_ref = "refs/remotes/origin/{}".format(default_branch)
    head = git_value(
        target,
        ["rev-parse", "HEAD"],
        "GIT_VALIDATE_FAILED",
        "Could not resolve repository HEAD.",
        (repository,),
    )
    remote_probe = run_git(["-C", str(target), "rev-parse", "--verify", remote_ref])
    if remote_probe.returncode != 0:
        if allow_missing_remote_ref:
            return {
                "service": target.name,
                "path": str(target),
                "default_branch": default_branch,
                "head": head,
                "remote_head": None,
                "ahead": None,
                "behind": None,
                "in_sync": False,
                "clean": True,
            }
        raise RepoSyncError(
            "REMOTE_BRANCH_NOT_FOUND",
            "The requested remote-tracking branch is missing.",
            3,
            status="BLOCKED",
        )
    remote_head = remote_probe.stdout.strip()
    counts = git_value(
        target,
        ["rev-list", "--left-right", "--count", "HEAD...{}".format(remote_ref)],
        "GIT_VALIDATE_FAILED",
        "Could not compare local and remote commits.",
        (repository,),
    ).split()
    if len(counts) != 2:
        raise RepoSyncError(
            "GIT_VALIDATE_FAILED",
            "Git returned an invalid ahead/behind result.",
            5,
        )
    try:
        ahead, behind = (int(counts[0]), int(counts[1]))
    except ValueError:
        raise RepoSyncError(
            "GIT_VALIDATE_FAILED",
            "Git returned an invalid ahead/behind result.",
            5,
        )
    return {
        "service": target.name,
        "path": str(target),
        "default_branch": default_branch,
        "head": head,
        "remote_head": remote_head,
        "ahead": ahead,
        "behind": behind,
        "in_sync": ahead == 0 and behind == 0,
        "clean": True,
    }


def inspect(arguments, target):
    data = inspect_repository(target, arguments.repository, arguments.default_branch)
    data["action"] = "inspected"
    return result(
        "inspect",
        "PASS",
        "OK",
        "Repository inspected.",
        data=data,
    )


def sync(arguments, target):
    secrets = (arguments.repository,)
    if not target.exists():
        completed = run_git(
            [
                "clone",
                "--origin",
                "origin",
                "--branch",
                arguments.default_branch,
                "--",
                arguments.repository,
                str(target),
            ]
        )
        if completed.returncode != 0:
            raise RepoSyncError(
                "GIT_CLONE_FAILED",
                "Git clone failed.",
                5,
                data={
                    "git_exit_code": completed.returncode,
                    "stderr": redact(completed.stderr.strip(), secrets),
                },
            )
        data = inspect_repository(target, arguments.repository, arguments.default_branch)
        data["action"] = "cloned"
        return result("sync", "PASS", "OK", "Repository cloned.", data=data)

    inspect_repository(
        target,
        arguments.repository,
        arguments.default_branch,
        allow_missing_remote_ref=True,
    )
    require_git(
        ["-C", str(target), "fetch", "--prune", "origin"],
        "GIT_FETCH_FAILED",
        "Git fetch failed.",
        secrets=secrets,
    )
    data = inspect_repository(target, arguments.repository, arguments.default_branch)
    if data["ahead"]:
        raise RepoSyncError(
            "LOCAL_COMMITS_PRESENT",
            "Service baseline contains commits not present on origin.",
            4,
            status="BLOCKED",
            data={"ahead": data["ahead"], "behind": data["behind"]},
        )

    action = "unchanged"
    if data["behind"]:
        remote_ref = "refs/remotes/origin/{}".format(arguments.default_branch)
        require_git(
            ["-C", str(target), "merge", "--ff-only", remote_ref],
            "GIT_FAST_FORWARD_FAILED",
            "Git fast-forward failed.",
            secrets=secrets,
        )
        action = "fast_forwarded"

    data = inspect_repository(target, arguments.repository, arguments.default_branch)
    if not data["in_sync"]:
        raise RepoSyncError(
            "SYNC_INCOMPLETE",
            "Repository did not reach the fetched origin commit.",
            5,
            data={"ahead": data["ahead"], "behind": data["behind"]},
        )
    data["action"] = action
    return result("sync", "PASS", "OK", "Repository synchronized.", data=data)


def build_parser():
    parser = JsonArgumentParser(prog="repo_sync.py", add_help=False)
    subparsers = parser.add_subparsers(dest="operation", required=True)
    for operation in ("inspect", "sync"):
        command = subparsers.add_parser(operation, add_help=False)
        command.add_argument("--workspace", required=True)
        command.add_argument("--service", required=True)
        command.add_argument("--repository", required=True)
        command.add_argument("--default-branch", required=True)
    return parser


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    operation = argv[0] if argv and argv[0] in ("inspect", "sync") else "unknown"
    arguments = None
    try:
        arguments = build_parser().parse_args(argv)
        operation = arguments.operation
        _, _, target = validate_inputs(arguments)
        payload = inspect(arguments, target) if operation == "inspect" else sync(arguments, target)
        emit(payload)
        return 0
    except RepoSyncError as error:
        emit(
            result(
                operation,
                error.status,
                error.code,
                error.summary,
                data=error.data,
            )
        )
        return error.exit_code
    except Exception as error:  # Defensive boundary: keep the CLI JSON contract.
        repository = getattr(arguments, "repository", "") if arguments else ""
        emit(
            result(
                operation,
                "FAIL",
                "INTERNAL_ERROR",
                "Unexpected repo-sync failure.",
                data={"error": redact(str(error), (repository,))},
            )
        )
        return 5


if __name__ == "__main__":
    sys.exit(main())
