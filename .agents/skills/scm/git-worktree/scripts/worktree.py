#!/usr/bin/env python3
"""Issue-centric Git Worktree operations with conservative cleanup."""

import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path


SKILL = "scm/git-worktree"
EXIT_INVALID_INPUT = 2
EXIT_MISSING_PREREQUISITE = 3
EXIT_CONFLICT = 4
EXIT_LOCAL_FAILURE = 5
EXIT_BLOCKED = 21


class SkillError(Exception):
    def __init__(self, status, code, summary, exit_code, data=None, evidence=None):
        super().__init__(summary)
        self.status = status
        self.code = code
        self.summary = summary
        self.exit_code = exit_code
        self.data = data or {}
        self.evidence = evidence or []


class JsonArgumentParser(argparse.ArgumentParser):
    def error(self, message):
        raise SkillError("FAIL", "INVALID_INPUT", message, EXIT_INVALID_INPUT)


def emit(operation, status, code, summary, data=None, evidence=None):
    result = {
        "schema_version": 1,
        "skill": SKILL,
        "operation": operation,
        "status": status,
        "code": code,
        "summary": summary,
        "data": data or {},
        "evidence": evidence or [],
    }
    print(json.dumps(result, sort_keys=True))


def run_git(cwd, *args, check=True):
    process = subprocess.run(
        ["git", "-C", os.fspath(cwd), *args],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    if check and process.returncode != 0:
        message = process.stderr.strip() or process.stdout.strip() or "Git command failed"
        raise SkillError(
            "FAIL",
            "GIT_OPERATION_FAILED",
            message,
            EXIT_LOCAL_FAILURE,
            evidence=["git " + " ".join(args[:2])],
        )
    return process


def safe_segment(value, label):
    if not value or value in (".", "..") or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", value):
        raise SkillError(
            "FAIL",
            "WORKTREE_INVALID_ID",
            "%s must be one safe path segment" % label,
            EXIT_INVALID_INPUT,
        )
    return value


def safe_ref(value):
    if (
        not value
        or value.startswith("-")
        or ".." in value
        or "//" in value
        or "@{" in value
        or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._/-]*", value)
    ):
        raise SkillError("FAIL", "INVALID_BASE_REF", "base-ref is not a safe Git ref", EXIT_INVALID_INPUT)
    return value


def is_within(path, root):
    try:
        path.relative_to(root)
        return True
    except ValueError:
        return False


def branch_for(work_item, issue, service):
    prefix = work_item.split("-", 1)[0].upper()
    category = {
        "REQ": "feature",
        "BUG": "fix",
        "INC": "hotfix",
        "TECH": "refactor",
        "MAINT": "chore",
    }.get(prefix)
    if category is None:
        raise SkillError(
            "FAIL",
            "UNSUPPORTED_WORK_ITEM_TYPE",
            "work-item must start with REQ, BUG, INC, TECH, or MAINT",
            EXIT_INVALID_INPUT,
        )
    return "%s/%s-%s-%s" % (category, work_item, issue, service)


def resolve_context(args, create_root=False):
    work_item = safe_segment(args.work_item, "work-item")
    issue = safe_segment(args.issue, "issue")
    service = safe_segment(args.service, "service")
    if not re.fullmatch(r"(?:REQ|BUG|INC|TECH|MAINT)-[A-Za-z0-9][A-Za-z0-9._-]*", work_item):
        raise SkillError(
            "FAIL",
            "UNSUPPORTED_WORK_ITEM_TYPE",
            "work-item must use REQ-, BUG-, INC-, TECH-, or MAINT-",
            EXIT_INVALID_INPUT,
        )
    if not re.fullmatch(r"ISSUE-[A-Za-z0-9][A-Za-z0-9._-]*", issue):
        raise SkillError(
            "FAIL",
            "WORKTREE_INVALID_ID",
            "issue must start with ISSUE- and remain one safe path segment",
            EXIT_INVALID_INPUT,
        )
    workspace_input = Path(args.workspace).expanduser()
    if not workspace_input.is_dir():
        raise SkillError("BLOCKED", "WORKSPACE_NOT_FOUND", "workspace does not exist", EXIT_MISSING_PREREQUISITE)
    workspace = workspace_input.resolve()
    repos_input = workspace / "repos"
    worktrees_input = workspace / "worktrees"
    if repos_input.is_symlink() or worktrees_input.is_symlink():
        raise SkillError("FAIL", "WORKSPACE_ROOT_SYMLINK", "repos and worktrees must not be symlinks", EXIT_CONFLICT)
    if not repos_input.is_dir():
        raise SkillError("BLOCKED", "REPOS_ROOT_NOT_FOUND", "repos directory does not exist", EXIT_MISSING_PREREQUISITE)
    if create_root:
        worktrees_input.mkdir(exist_ok=True)
    if not worktrees_input.is_dir():
        raise SkillError("BLOCKED", "WORKTREES_ROOT_NOT_FOUND", "worktrees directory does not exist", EXIT_MISSING_PREREQUISITE)

    repos_root = repos_input.resolve()
    worktrees_root = worktrees_input.resolve()
    if not is_within(repos_root, workspace) or not is_within(worktrees_root, workspace):
        raise SkillError("FAIL", "WORKTREE_PATH_ESCAPE", "runtime roots escape workspace", EXIT_CONFLICT)
    if repos_root == worktrees_root or is_within(worktrees_root, repos_root) or is_within(repos_root, worktrees_root):
        raise SkillError("FAIL", "WORKTREE_REPOS_FORBIDDEN", "repos and worktrees overlap", EXIT_CONFLICT)

    source_input = repos_root / service
    if source_input.is_symlink() or not source_input.is_dir():
        raise SkillError(
            "BLOCKED",
            "SOURCE_REPOSITORY_NOT_FOUND",
            "repos/%s is not an independent Git repository" % service,
            EXIT_MISSING_PREREQUISITE,
        )
    source_git = source_input / ".git"
    if source_git.is_symlink():
        raise SkillError(
            "FAIL",
            "SOURCE_REPOSITORY_UNSAFE",
            "source .git must not be a symbolic link",
            EXIT_CONFLICT,
        )
    if not source_git.is_dir():
        raise SkillError(
            "BLOCKED",
            "SOURCE_REPOSITORY_NOT_FOUND",
            "repos/%s is not an independent Git repository" % service,
            EXIT_MISSING_PREREQUISITE,
        )
    source = source_input.resolve()
    if not is_within(source, repos_root):
        raise SkillError("FAIL", "WORKTREE_PATH_ESCAPE", "source repository escapes repos", EXIT_CONFLICT)
    top = Path(run_git(source, "rev-parse", "--show-toplevel").stdout.strip()).resolve()
    if top != source:
        raise SkillError("FAIL", "SOURCE_REPOSITORY_MISMATCH", "source is not the repository top level", EXIT_CONFLICT)
    if common_dir(source) != source_git.resolve():
        raise SkillError(
            "FAIL",
            "SOURCE_REPOSITORY_UNSAFE",
            "source Git common directory escapes the independent repository",
            EXIT_CONFLICT,
        )

    target_input = worktrees_root / work_item / (issue + "-" + service)
    target = target_input.resolve(strict=False)
    if target_input.is_symlink() or not is_within(target, worktrees_root) or is_within(target, repos_root):
        raise SkillError("FAIL", "WORKTREE_PATH_ESCAPE", "derived Worktree target is unsafe", EXIT_CONFLICT)
    return {
        "workspace": workspace,
        "repos_root": repos_root,
        "worktrees_root": worktrees_root,
        "source": source,
        "target": target,
        "branch": branch_for(work_item, issue, service),
        "work_item": work_item,
        "issue": issue,
        "service": service,
    }


def worktree_records(source):
    output = run_git(source, "worktree", "list", "--porcelain", "-z").stdout
    records = []
    current = None
    for token in output.split("\0"):
        if not token:
            continue
        if token.startswith("worktree "):
            if current is not None:
                records.append(current)
            current = {"path": token[len("worktree ") :], "locked": False}
        elif current is not None:
            key, _, value = token.partition(" ")
            if key == "locked":
                current["locked"] = True
                current["lock_reason"] = value
            else:
                current[key] = value
    if current is not None:
        records.append(current)
    return records


def record_for(source, target):
    matches = []
    for record in worktree_records(source):
        try:
            registered = Path(record["path"]).resolve(strict=False)
        except (KeyError, OSError):
            continue
        if registered == target:
            matches.append(record)
    if len(matches) > 1:
        raise SkillError("FAIL", "WORKTREE_METADATA_AMBIGUOUS", "target is registered more than once", EXIT_CONFLICT)
    return matches[0] if matches else None


def common_dir(path):
    raw = run_git(path, "rev-parse", "--git-common-dir").stdout.strip()
    candidate = Path(raw)
    if not candidate.is_absolute():
        candidate = path / candidate
    return candidate.resolve()


def verify_registered(context, record):
    target = context["target"]
    branch = context["branch"]
    if record.get("locked"):
        raise SkillError("BLOCKED", "WORKTREE_LOCKED", "Worktree is locked", EXIT_BLOCKED)
    if not target.is_dir() or target.is_symlink():
        raise SkillError("FAIL", "WORKTREE_STALE_REGISTRATION", "registered Worktree path is missing or unsafe", EXIT_CONFLICT)
    git_marker = target / ".git"
    if git_marker.is_symlink() or not git_marker.is_file():
        raise SkillError("FAIL", "WORKTREE_REPO_MISMATCH", "target .git is not a safe Git Worktree marker", EXIT_CONFLICT)
    top = Path(run_git(target, "rev-parse", "--show-toplevel").stdout.strip()).resolve()
    if top != target:
        raise SkillError("FAIL", "WORKTREE_REPO_MISMATCH", "target is not its Git top level", EXIT_CONFLICT)
    expected_ref = "refs/heads/" + branch
    if record.get("branch") != expected_ref:
        raise SkillError("BLOCKED", "WORKTREE_BRANCH_MISMATCH", "registered Branch does not match Issue", EXIT_BLOCKED)
    if common_dir(target) != common_dir(context["source"]):
        raise SkillError("BLOCKED", "WORKTREE_REPO_MISMATCH", "Worktree belongs to another repository", EXIT_BLOCKED)


def result_data(context):
    return {
        "branch": context["branch"],
        "source_repository": os.fspath(context["source"]),
        "worktree": os.fspath(context["target"]),
    }


def create_worktree(args):
    context = resolve_context(args, create_root=True)
    source = context["source"]
    target = context["target"]
    record = record_for(source, target)
    if record is not None:
        verify_registered(context, record)
        return "PASS", "ALREADY_EXISTS", "worktree already exists", result_data(context), ["registered Worktree verified"]
    if target.exists() or target.is_symlink():
        raise SkillError("FAIL", "WORKTREE_NOT_REGISTERED", "target exists but is not a registered Worktree", EXIT_CONFLICT)
    dirty = run_git(source, "status", "--porcelain=v1", "--untracked-files=all").stdout
    if dirty:
        raise SkillError("BLOCKED", "SOURCE_REPOSITORY_DIRTY", "source repository is dirty", EXIT_BLOCKED)
    base_ref = safe_ref(args.base_ref)
    base_commit = run_git(source, "rev-parse", "--verify", base_ref + "^{commit}").stdout.strip()
    branch_ref = "refs/heads/" + context["branch"]
    branch_check = run_git(source, "show-ref", "--verify", "--quiet", branch_ref, check=False)
    target.parent.mkdir(parents=True, exist_ok=True)
    if branch_check.returncode == 0:
        branch_commit = run_git(source, "rev-parse", "--verify", branch_ref + "^{commit}").stdout.strip()
        if branch_commit != base_commit:
            raise SkillError("FAIL", "BRANCH_BASE_MISMATCH", "existing Branch does not match base-ref", EXIT_CONFLICT)
        run_git(source, "worktree", "add", os.fspath(target), context["branch"])
    else:
        run_git(source, "worktree", "add", "-b", context["branch"], os.fspath(target), base_ref)
    record = record_for(source, target)
    if record is None:
        raise SkillError("FAIL", "WORKTREE_POSTCONDITION_FAILED", "Git did not register the Worktree", EXIT_LOCAL_FAILURE)
    verify_registered(context, record)
    return "PASS", "OK", "worktree created", result_data(context), ["base commit " + base_commit]


def inspect_worktree(args):
    context = resolve_context(args)
    record = record_for(context["source"], context["target"])
    if record is None:
        if context["target"].exists() or context["target"].is_symlink():
            raise SkillError("FAIL", "WORKTREE_NOT_REGISTERED", "target exists but is not registered", EXIT_CONFLICT)
        raise SkillError("BLOCKED", "WORKTREE_NOT_FOUND", "Issue Worktree does not exist", EXIT_MISSING_PREREQUISITE)
    verify_registered(context, record)
    data = result_data(context)
    data["head"] = run_git(context["target"], "rev-parse", "HEAD").stdout.strip()
    data["dirty"] = bool(run_git(context["target"], "status", "--porcelain=v1", "--untracked-files=all").stdout)
    return "PASS", "OK", "worktree verified", data, ["registration, Branch, and common Git directory verified"]


def cleanup_worktree(args):
    context = resolve_context(args)
    source = context["source"]
    target = context["target"]
    record = record_for(source, target)
    exists = target.exists() or target.is_symlink()
    if record is None and not exists:
        return "PASS", "ALREADY_ABSENT", "worktree is already absent", result_data(context), []
    if record is None:
        raise SkillError("FAIL", "WORKTREE_NOT_REGISTERED", "target exists but is not registered", EXIT_CONFLICT)
    if not exists:
        raise SkillError("FAIL", "WORKTREE_STALE_REGISTRATION", "Worktree is registered but missing", EXIT_CONFLICT)
    verify_registered(context, record)
    dirty = run_git(
        target,
        "status",
        "--porcelain=v1",
        "--untracked-files=all",
        "--ignored=matching",
    ).stdout
    if dirty:
        raise SkillError(
            "BLOCKED",
            "WORKTREE_DIRTY",
            "Worktree has staged, unstaged, untracked, or ignored content",
            EXIT_BLOCKED,
            data={"entries": len(dirty.splitlines())},
        )
    run_git(source, "worktree", "remove", os.fspath(target))
    if target.exists() or record_for(source, target) is not None:
        raise SkillError("FAIL", "WORKTREE_POSTCONDITION_FAILED", "Worktree removal was incomplete", EXIT_LOCAL_FAILURE)
    branch_ref = "refs/heads/" + context["branch"]
    if run_git(source, "show-ref", "--verify", "--quiet", branch_ref, check=False).returncode != 0:
        raise SkillError("FAIL", "WORKTREE_POSTCONDITION_FAILED", "Issue Branch was unexpectedly removed", EXIT_LOCAL_FAILURE)
    return "PASS", "REMOVED", "worktree removed; Branch retained", result_data(context), ["clean status verified"]


def parser():
    result = JsonArgumentParser(prog="worktree.py", add_help=False)
    subparsers = result.add_subparsers(dest="operation", required=True)
    for operation in ("create", "inspect", "cleanup"):
        sub = subparsers.add_parser(operation, add_help=False)
        sub.add_argument("--workspace", required=True)
        sub.add_argument("--work-item", required=True)
        sub.add_argument("--issue", required=True)
        sub.add_argument("--service", required=True)
        if operation == "create":
            sub.add_argument("--base-ref", required=True)
    return result


def main(argv=None):
    if sys.version_info < (3, 9):
        emit("unknown", "BLOCKED", "RUNTIME_UNSUPPORTED", "CPython 3.9 or newer is required")
        return EXIT_BLOCKED
    operation = "unknown"
    try:
        args = parser().parse_args(argv)
        operation = args.operation
        handler = {"create": create_worktree, "inspect": inspect_worktree, "cleanup": cleanup_worktree}[operation]
        status, code, summary, data, evidence = handler(args)
        emit(operation, status, code, summary, data, evidence)
        return 0
    except SkillError as error:
        emit(operation, error.status, error.code, error.summary, error.data, error.evidence)
        return error.exit_code
    except (OSError, RuntimeError, UnicodeError, subprocess.SubprocessError) as error:
        emit(operation, "FAIL", "LOCAL_OPERATION_FAILED", str(error), {}, [])
        return EXIT_LOCAL_FAILURE


if __name__ == "__main__":
    sys.exit(main())
