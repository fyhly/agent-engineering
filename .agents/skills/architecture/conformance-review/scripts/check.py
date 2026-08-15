#!/usr/bin/env python3
"""Read-only Architecture Conformance Review for the Workspace."""

import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path


SKILL = "architecture/conformance-review"
EXIT_INVALID_INPUT = 2
EXIT_CONFLICT = 4
EXIT_LOCAL_FAILURE = 5

REQUIRED_DIRECTORIES = (
    ".agents/workflows",
    ".agents/policies",
    ".agents/roles",
    ".agents/templates",
    ".agents/skills",
    "docs/system/domains",
    "docs/architecture",
    "docs/design",
    "docs/rfcs",
    "docs/adr",
    "docs/testing",
    "docs/runbooks",
    "docs/postmortems",
    "work/requirements",
    "work/bugs",
    "work/incidents",
    "work/tech-debt",
    "work/maintenance",
    "repos",
    "worktrees",
)

REQUIRED_FILES = (
    "AGENTS.md",
    "README.md",
    ".gitignore",
    ".agents/README.md",
    "docs/architecture/agent-engineering-workspace.md",
    "docs/system/services.yaml",
    "docs/system/dependencies.yaml",
    "docs/system/environments.yaml",
    "docs/system/README.md",
    "docs/system/domains/README.md",
    "docs/design/README.md",
    "docs/rfcs/README.md",
    "docs/adr/README.md",
    "docs/testing/README.md",
    "docs/runbooks/README.md",
    "docs/postmortems/README.md",
    "work/README.md",
    "work/requirements/README.md",
    "work/bugs/README.md",
    "work/incidents/README.md",
    "work/tech-debt/README.md",
    "work/maintenance/README.md",
    "repos/README.md",
    "worktrees/README.md",
    ".agents/workflows/intake.md",
    ".agents/workflows/requirement.md",
    ".agents/workflows/bug.md",
    ".agents/workflows/incident.md",
    ".agents/workflows/tech-debt.md",
    ".agents/workflows/maintenance.md",
    ".agents/workflows/documentation.md",
    ".agents/workflows/planning.md",
    ".agents/workflows/development.md",
    ".agents/workflows/troubleshooting.md",
    ".agents/workflows/review.md",
    ".agents/workflows/promotion.md",
    ".agents/workflows/release.md",
    ".agents/policies/architecture.md",
    ".agents/policies/decision-making.md",
    ".agents/policies/service-boundary.md",
    ".agents/policies/git.md",
    ".agents/policies/coding.md",
    ".agents/policies/testing.md",
    ".agents/policies/debugging.md",
    ".agents/policies/compatibility.md",
    ".agents/policies/environments.md",
    ".agents/policies/deployment.md",
    ".agents/policies/rollback.md",
    ".agents/policies/production-safety.md",
    ".agents/policies/documentation.md",
    ".agents/policies/definition-of-ready.md",
    ".agents/policies/definition-of-done.md",
    ".agents/policies/environment-gates.md",
    ".agents/roles/analyst.md",
    ".agents/roles/architect.md",
    ".agents/roles/planner.md",
    ".agents/roles/developer.md",
    ".agents/roles/debugger.md",
    ".agents/roles/tester.md",
    ".agents/roles/documenter.md",
    ".agents/roles/reviewer.md",
    ".agents/templates/requirement.md",
    ".agents/templates/bug.md",
    ".agents/templates/incident.md",
    ".agents/templates/tech-debt.md",
    ".agents/templates/maintenance.md",
    ".agents/templates/issue.md",
    ".agents/templates/plan.md",
    ".agents/templates/decision.md",
    ".agents/templates/adr.md",
    ".agents/templates/postmortem.md",
    ".agents/templates/release.md",
    ".agents/skills/scm/repo-sync/SKILL.md",
    ".agents/skills/scm/repo-sync/scripts/repo_sync.py",
    ".agents/skills/scm/git-worktree/SKILL.md",
    ".agents/skills/scm/git-worktree/scripts/worktree.py",
    ".agents/skills/scm/git-commit/SKILL.md",
    ".agents/skills/scm/pull-request/SKILL.md",
    ".agents/skills/scm/ci-status/SKILL.md",
    ".agents/skills/architecture/impact-analysis/SKILL.md",
    ".agents/skills/architecture/issue-planning/SKILL.md",
    ".agents/skills/architecture/conformance-review/SKILL.md",
    ".agents/skills/architecture/conformance-review/scripts/check.py",
    ".agents/skills/testing/test-execution/SKILL.md",
    ".agents/skills/diagnostics/troubleshooting/SKILL.md",
    ".agents/skills/diagnostics/log-analysis/SKILL.md",
    ".agents/skills/diagnostics/metrics/SKILL.md",
    ".agents/skills/diagnostics/tracing/SKILL.md",
    ".agents/skills/diagnostics/database-query/SKILL.md",
    ".agents/skills/delivery/artifact-build/SKILL.md",
    ".agents/skills/delivery/deploy/SKILL.md",
    ".agents/skills/delivery/verify/SKILL.md",
    ".agents/skills/delivery/rollback/SKILL.md",
    ".agents/skills/delivery/production-check/SKILL.md",
    ".agents/skills/documentation/find-document/SKILL.md",
    ".agents/skills/documentation/maintain-docs/SKILL.md",
    ".agents/skills/documentation/consistency-check/SKILL.md",
    ".agents/skills/infrastructure/external-adapter/SKILL.md",
    ".agents/skills/infrastructure/external-adapter/scripts/adapter_stub.py",
)

FORBIDDEN_TOP_LEVEL = ("contracts", "scripts", "config", "releases", "system", "adr", "issues", "plans")
WORK_TYPES = {
    "requirements": "REQ-",
    "bugs": "BUG-",
    "incidents": "INC-",
    "tech-debt": "TECH-",
    "maintenance": "MAINT-",
}
SCRIPT_SUFFIXES = (".py", ".sh", ".bash", ".zsh", ".js", ".ts", ".rb", ".pl")


class InvalidInput(Exception):
    pass


class JsonArgumentParser(argparse.ArgumentParser):
    def error(self, message):
        raise InvalidInput(message)


def finding(findings, check, path, message):
    findings.append({"check": check, "path": path, "message": message})


def read_text(path):
    return path.read_text(encoding="utf-8")


def check_required(workspace, findings, passed):
    for relative in REQUIRED_DIRECTORIES:
        if not (workspace / relative).is_dir():
            finding(findings, "required_directory", relative, "required directory is missing")
    for relative in REQUIRED_FILES:
        if not (workspace / relative).is_file():
            finding(findings, "required_file", relative, "required file is missing")
    if not findings:
        passed.append("required Workspace structure")


def check_forbidden(workspace, findings, passed):
    before = len(findings)
    for name in FORBIDDEN_TOP_LEVEL:
        if (workspace / name).exists():
            finding(findings, "forbidden_directory", name, "forbidden top-level concept exists")
    if (workspace / ".agents" / "contracts").exists():
        finding(findings, "forbidden_directory", ".agents/contracts", "forbidden Agent contracts directory exists")
    if len(findings) == before:
        passed.append("forbidden directories absent")


def check_work_items(workspace, findings, passed):
    before = len(findings)
    work = workspace / "work"
    if not work.is_dir():
        return
    actual_types = {entry.name for entry in work.iterdir() if entry.is_dir()}
    for extra in sorted(actual_types - set(WORK_TYPES)):
        finding(findings, "work_item_type", "work/" + extra, "unapproved sixth Work Item type")
    for type_name, prefix in WORK_TYPES.items():
        type_root = work / type_name
        if not type_root.is_dir():
            continue
        for item in type_root.iterdir():
            if not item.is_dir():
                continue
            relative = item.relative_to(workspace).as_posix()
            if not item.name.startswith(prefix):
                finding(findings, "work_item_id", relative, "Work Item ID does not match its type")
            for misplaced in ("releases",):
                if (item / misplaced).exists():
                    finding(findings, "release_ownership", relative + "/" + misplaced, "Release directory must be singular release/")
            issues = item / "issues"
            plans = item / "plans"
            if issues.exists() and not issues.is_dir():
                finding(findings, "issue_ownership", relative + "/issues", "issues must be a directory")
            if plans.exists() and not plans.is_dir():
                finding(findings, "plan_ownership", relative + "/plans", "plans must be a directory")
            issue_names = set()
            plan_names = set()
            if issues.is_dir():
                issue_names = {path.name for path in issues.glob("*.md") if path.name != "README.md"}
                for name in issue_names:
                    if not name.startswith("ISSUE-"):
                        finding(findings, "issue_name", relative + "/issues/" + name, "Issue filename must be <issue-id>-<service>.md")
            if plans.is_dir():
                plan_names = {path.name for path in plans.glob("*.md") if path.name not in ("README.md", "overview.md")}
                for name in plan_names:
                    if not name.startswith("ISSUE-"):
                        finding(findings, "plan_name", relative + "/plans/" + name, "Plan filename must be <issue-id>-<service>.md")
            for name in sorted(issue_names ^ plan_names):
                finding(findings, "issue_plan_pair", relative, "Issue and Plan do not have a one-to-one filename pair: " + name)
            release = item / "release"
            if release.is_dir():
                for name in ("manifest.yaml", "rollout.md", "verification.md"):
                    if not (release / name).is_file():
                        finding(findings, "release_schema", relative + "/release/" + name, "required Release file is missing")
    if len(findings) == before:
        passed.append("five Work Item types and owned Issue/Plan/Release paths")


def git_output(workspace, *args):
    return subprocess.run(
        ["git", "-C", os.fspath(workspace), *args],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )


def check_git_model(workspace, findings, passed):
    before = len(findings)
    if (workspace / ".gitmodules").exists():
        finding(findings, "submodule", ".gitmodules", "Workspace must not use Git Submodules")
    probe = git_output(workspace, "rev-parse", "--show-toplevel")
    if probe.returncode != 0 or Path(probe.stdout.strip()).resolve() != workspace:
        finding(findings, "workspace_git", ".git", "Workspace is not its own Git repository")
    else:
        index = git_output(workspace, "ls-files", "-s")
        if index.returncode != 0:
            finding(findings, "workspace_git", ".git/index", "Workspace Git index could not be inspected")
        for line in index.stdout.splitlines():
            path = line.split("\t", 1)[-1]
            if line.startswith("160000 "):
                finding(findings, "gitlink", path, "Workspace index contains a gitlink")
            if (
                path.startswith("repos/")
                and path != "repos/README.md"
                or path.startswith("worktrees/")
                and path != "worktrees/README.md"
            ):
                finding(
                    findings,
                    "runtime_tracked",
                    path,
                    "Workspace Git must not track service code or Worktree content",
                )
    repos = workspace / "repos"
    if repos.is_dir():
        if repos.is_symlink():
            finding(findings, "independent_repository", "repos", "repos root must not be a symbolic link")
        for service in repos.iterdir():
            if service.is_dir():
                relative = service.relative_to(workspace).as_posix()
                git_directory = service / ".git"
                if (service / ".gitmodules").exists():
                    finding(findings, "submodule", relative, "service baseline contains .gitmodules")
                if service.is_symlink() or git_directory.is_symlink() or not git_directory.is_dir():
                    finding(findings, "independent_repository", relative, "repos/<service> must have a safe independent .git directory")
                    continue
                top = git_output(service, "rev-parse", "--show-toplevel")
                common = git_output(service, "rev-parse", "--git-common-dir")
                if top.returncode != 0 or common.returncode != 0:
                    finding(findings, "independent_repository", relative, "service path is not a valid Git repository")
                    continue
                common_path = Path(common.stdout.strip())
                if not common_path.is_absolute():
                    common_path = service / common_path
                if Path(top.stdout.strip()).resolve() != service.resolve() or common_path.resolve() != git_directory.resolve():
                    finding(findings, "independent_repository", relative, "service Git top-level or common directory crosses its independent boundary")
    ignore = workspace / ".gitignore"
    if ignore.is_file():
        rules = set(read_text(ignore).splitlines())
        for rule in ("/repos/*", "!/repos/README.md", "/worktrees/*", "!/worktrees/README.md"):
            if rule not in rules:
                finding(findings, "runtime_ignore", ".gitignore", "missing runtime rule: " + rule)
    if len(findings) == before:
        passed.append("independent repositories, no Submodules or gitlinks")


def check_worktrees(workspace, findings, passed):
    before = len(findings)
    root = workspace / "worktrees"
    if not root.is_dir():
        return
    if root.is_symlink():
        finding(findings, "issue_worktree_path", "worktrees", "worktrees root must not be a symbolic link")
        return
    for item in root.iterdir():
        if not item.is_dir():
            continue
        if item.is_symlink():
            finding(findings, "issue_worktree_path", item.relative_to(workspace).as_posix(), "Work Item Worktree directory must not be a symbolic link")
            continue
        if not re.fullmatch(r"(?:REQ|BUG|INC|TECH|MAINT)-[A-Za-z0-9._-]+", item.name):
            finding(findings, "worktree_work_item", item.relative_to(workspace).as_posix(), "invalid Work Item directory")
        for target in item.iterdir():
            relative = target.relative_to(workspace).as_posix()
            if target.is_symlink() or not target.is_dir() or not target.name.startswith("ISSUE-") or "-" not in target.name[len("ISSUE-") :]:
                finding(findings, "issue_worktree_path", relative, "expected <issue-id>-<service> Issue Worktree")
                continue
            git_marker = target / ".git"
            if git_marker.is_symlink() or not git_marker.is_file():
                finding(findings, "issue_worktree_git", relative, "runtime directory is not a Git Worktree")
                continue
            top = git_output(target, "rev-parse", "--show-toplevel")
            common = git_output(target, "rev-parse", "--git-common-dir")
            if top.returncode != 0 or common.returncode != 0:
                finding(findings, "issue_worktree_git", relative, "runtime directory is not a valid Git Worktree")
                continue
            common_path = Path(common.stdout.strip())
            if not common_path.is_absolute():
                common_path = target / common_path
            repos_root = workspace / "repos"
            try:
                common_path.resolve().relative_to(repos_root.resolve())
                common_is_in_repos = True
            except ValueError:
                common_is_in_repos = False
            if Path(top.stdout.strip()).resolve() != target.resolve() or not common_is_in_repos:
                finding(findings, "issue_worktree_git", relative, "Worktree top-level or common Git directory crosses the Workspace boundary")
    if len(findings) == before:
        passed.append("Issue-centric Worktree paths")


def check_skill_scripts(workspace, findings, passed):
    before = len(findings)
    skills = workspace / ".agents" / "skills"
    if not skills.is_dir():
        return
    for path in skills.rglob("*"):
        if not path.is_file() or path.name == "SKILL.md":
            continue
        if path.suffix.lower() in SCRIPT_SUFFIXES or os.access(os.fspath(path), os.X_OK):
            relative = path.relative_to(skills)
            if "scripts" not in relative.parts:
                finding(findings, "skill_script_location", path.relative_to(workspace).as_posix(), "Skill executable must be in its scripts/ directory")
    if len(findings) == before:
        passed.append("Skill scripts are self-contained")


def check_baseline_semantics(workspace, findings, passed):
    before = len(findings)
    agents_path = workspace / "AGENTS.md"
    architecture_path = workspace / "docs" / "architecture" / "agent-engineering-workspace.md"
    if not agents_path.is_file() or not architecture_path.is_file():
        return
    combined = read_text(agents_path) + "\n" + read_text(architecture_path)
    required = {
        "Issue-level Worktree": "<issue-id>-<service>",
        "Build Once": "目标默认分支最终 Source Commit",
        "Documentation Maintenance": "Documentation Maintenance",
        "Postmortem ownership": "work/incidents/<id>/postmortem.md",
        "Bootstrap": "Bootstrap",
        "No Emergency shortcut": "Emergency",
        "No Submodule": "Git Submodule",
    }
    for name, token in required.items():
        if token not in combined:
            finding(findings, "baseline_semantics", "AGENTS.md + architecture", "missing confirmed semantic: " + name)
    if len(findings) == before:
        passed.append("confirmed architecture semantics")


def run_checks(workspace):
    findings = []
    passed = []
    check_required(workspace, findings, passed)
    check_forbidden(workspace, findings, passed)
    check_work_items(workspace, findings, passed)
    check_git_model(workspace, findings, passed)
    check_worktrees(workspace, findings, passed)
    check_skill_scripts(workspace, findings, passed)
    check_baseline_semantics(workspace, findings, passed)
    return findings, passed


def emit(status, code, summary, data, evidence):
    print(
        json.dumps(
            {
                "schema_version": 1,
                "skill": SKILL,
                "operation": "check",
                "status": status,
                "code": code,
                "summary": summary,
                "data": data,
                "evidence": evidence,
            },
            sort_keys=True,
        )
    )


def parser():
    result = JsonArgumentParser(prog="check.py", add_help=False)
    sub = result.add_subparsers(dest="operation", required=True)
    check = sub.add_parser("check", add_help=False)
    check.add_argument("--workspace", required=True)
    return result


def main(argv=None):
    if sys.version_info < (3, 9):
        emit("BLOCKED", "RUNTIME_UNSUPPORTED", "CPython 3.9 or newer is required", {}, [])
        return 21
    try:
        args = parser().parse_args(argv)
        workspace = Path(args.workspace).expanduser()
        if not workspace.is_dir():
            raise InvalidInput("workspace must be an existing directory")
        workspace = workspace.resolve()
        findings, passed = run_checks(workspace)
        if findings:
            emit(
                "FAIL",
                "ARCHITECTURE_NONCONFORMANT",
                "%d blocking conformance finding(s)" % len(findings),
                {"findings": findings, "passed_checks": passed},
                ["read-only filesystem and Git metadata inspection"],
            )
            return EXIT_CONFLICT
        emit(
            "PASS",
            "OK",
            "architecture conformance checks passed",
            {"findings": [], "passed_checks": passed},
            ["read-only filesystem and Git metadata inspection"],
        )
        return 0
    except InvalidInput as error:
        emit("FAIL", "INVALID_INPUT", str(error), {}, [])
        return EXIT_INVALID_INPUT
    except (OSError, RuntimeError, UnicodeError, subprocess.SubprocessError) as error:
        emit("FAIL", "LOCAL_OPERATION_FAILED", str(error), {}, [])
        return EXIT_LOCAL_FAILURE


if __name__ == "__main__":
    sys.exit(main())
