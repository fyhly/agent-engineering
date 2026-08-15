#!/usr/bin/env python3
"""Validate external adapter requests without contacting a provider."""

import argparse
import datetime
import json
import re
import sys


SKILL = "infrastructure/external-adapter"
OPERATIONS = (
    "pr-create",
    "ci-status",
    "artifact-build",
    "deploy",
    "verify",
    "rollback",
    "production-check",
    "log-query",
    "metrics-query",
    "trace-query",
    "db-query",
)
FIELDS = (
    "provider",
    "repository",
    "service",
    "work_item",
    "issue",
    "head",
    "base",
    "commit",
    "default_branch",
    "pr_id",
    "ci_run_id",
    "artifact_digest",
    "release_manifest",
    "environment",
    "deployment_id",
    "approval_id",
    "reason",
    "query",
    "start_time",
    "end_time",
    "trace_id",
    "database",
)
REQUIRED_FIELDS = {
    "pr-create": ("repository", "work_item", "issue", "head", "base", "commit"),
    "ci-status": ("repository", "commit", "pr_id"),
    "artifact-build": (
        "repository",
        "service",
        "default_branch",
        "commit",
    ),
    "deploy": (
        "service",
        "work_item",
        "commit",
        "environment",
        "artifact_digest",
        "release_manifest",
    ),
    "verify": (
        "service",
        "work_item",
        "commit",
        "environment",
        "artifact_digest",
        "deployment_id",
        "release_manifest",
    ),
    "rollback": (
        "service",
        "environment",
        "artifact_digest",
        "deployment_id",
        "release_manifest",
        "reason",
    ),
    "production-check": (
        "service",
        "environment",
        "artifact_digest",
        "deployment_id",
        "release_manifest",
        "approval_id",
    ),
    "log-query": (
        "service",
        "environment",
        "query",
        "start_time",
        "end_time",
    ),
    "metrics-query": (
        "service",
        "environment",
        "query",
        "start_time",
        "end_time",
    ),
    "trace-query": (
        "service",
        "environment",
        "trace_id",
        "start_time",
        "end_time",
    ),
    "db-query": ("service", "environment", "database", "query"),
}
REQUIRED_EVIDENCE = {
    "pr-create": ("local-gate", "self-review"),
    "artifact-build": ("merged", "ci-pass", "review-pass"),
    "deploy": ("artifact-recorded",),
    "rollback": ("rollback-plan",),
    "production-check": ("production-deploy",),
    "db-query": ("read-only-query",),
}
IDENTIFIER_PATTERN = re.compile(r"[A-Za-z0-9][A-Za-z0-9._:/-]*\Z")
PROVIDER_PATTERN = re.compile(r"[a-z0-9][a-z0-9-]*\Z")
EVIDENCE_PATTERN = re.compile(r"[a-z][a-z0-9-]*\Z")
COMMIT_PATTERN = re.compile(r"(?:[0-9a-fA-F]{40}|[0-9a-fA-F]{64})\Z")
DIGEST_PATTERN = re.compile(r"sha256:[0-9a-fA-F]{64}\Z")
ENVIRONMENTS = ("daily", "staging", "production")


class ContractError(Exception):
    def __init__(self, code, summary, exit_code, status, data=None):
        super().__init__(summary)
        self.code = code
        self.summary = summary
        self.exit_code = exit_code
        self.status = status
        self.data = data or {}


class JsonArgumentParser(argparse.ArgumentParser):
    def error(self, _message):
        raise ContractError(
            "INVALID_ARGUMENT",
            "Arguments are invalid.",
            2,
            "FAIL",
        )


def payload(operation, status, code, summary, data=None, evidence=None):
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


def emit(result):
    print(json.dumps(result, sort_keys=True, separators=(",", ":")))


def parse_evidence(values):
    evidence = {}
    for value in values:
        if "=" not in value:
            raise ContractError(
                "INVALID_FORMAT",
                "Evidence must use KEY=REFERENCE format.",
                2,
                "FAIL",
            )
        name, reference = value.split("=", 1)
        if (
            not EVIDENCE_PATTERN.fullmatch(name)
            or not reference
            or any(character in reference for character in "\r\n\x00")
            or name in evidence
        ):
            raise ContractError(
                "INVALID_FORMAT",
                "Evidence format is invalid or duplicated.",
                2,
                "FAIL",
            )
        evidence[name] = reference
    return evidence


def parse_time(value):
    try:
        return datetime.datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        raise ContractError(
            "INVALID_FORMAT",
            "Timestamp must be ISO-8601.",
            2,
            "FAIL",
        )


def validate_formats(arguments, evidence):
    if arguments.provider and not PROVIDER_PATTERN.fullmatch(arguments.provider):
        raise ContractError("INVALID_FORMAT", "Provider format is invalid.", 2, "FAIL")

    for field in (
        "service",
        "work_item",
        "issue",
        "head",
        "base",
        "default_branch",
        "pr_id",
        "ci_run_id",
        "release_manifest",
        "deployment_id",
        "approval_id",
        "trace_id",
        "database",
    ):
        value = getattr(arguments, field)
        if value and not IDENTIFIER_PATTERN.fullmatch(value):
            raise ContractError(
                "INVALID_FORMAT",
                "{} format is invalid.".format(field.replace("_", "-")),
                2,
                "FAIL",
            )

    if arguments.commit and not COMMIT_PATTERN.fullmatch(arguments.commit):
        raise ContractError("INVALID_FORMAT", "Commit must be a full Git object ID.", 2, "FAIL")
    if arguments.artifact_digest and not DIGEST_PATTERN.fullmatch(arguments.artifact_digest):
        raise ContractError(
            "INVALID_FORMAT",
            "Artifact Digest must be sha256 followed by 64 hexadecimal characters.",
            2,
            "FAIL",
        )
    if arguments.environment and arguments.environment not in ENVIRONMENTS:
        raise ContractError(
            "INVALID_FORMAT",
            "Environment must be daily, staging, or production.",
            2,
            "FAIL",
        )
    if arguments.operation == "production-check" and arguments.environment:
        if arguments.environment != "production":
            raise ContractError(
                "INVALID_FORMAT",
                "production-check requires the production environment.",
                2,
                "FAIL",
            )

    if arguments.start_time:
        start_time = parse_time(arguments.start_time)
    else:
        start_time = None
    if arguments.end_time:
        end_time = parse_time(arguments.end_time)
    else:
        end_time = None
    if start_time and end_time:
        try:
            valid_order = start_time < end_time
        except TypeError:
            valid_order = False
        if not valid_order:
            raise ContractError(
                "INVALID_FORMAT",
                "The time range must use compatible zones and start before end.",
                2,
                "FAIL",
            )

    if arguments.operation == "deploy":
        if arguments.environment == "daily" and "local-gate" not in evidence:
            return ("evidence:local-gate",)
        if arguments.environment == "staging" and "daily-gate" not in evidence:
            return ("evidence:daily-gate",)
        if arguments.environment == "production":
            missing = []
            if "staging-gate" not in evidence:
                missing.append("evidence:staging-gate")
            if not arguments.approval_id:
                missing.append("--approval-id")
            return tuple(missing)
    if arguments.operation == "production-check" and "staging-gate" not in evidence:
        return ("evidence:staging-gate",)
    if arguments.operation == "rollback" and arguments.environment == "production":
        missing = []
        if "rollback-authorized" not in evidence:
            missing.append("evidence:rollback-authorized")
        if not arguments.approval_id:
            missing.append("--approval-id")
        return tuple(missing)
    return ()


def validate_request(arguments):
    evidence = parse_evidence(arguments.evidence)
    dynamic_missing = validate_formats(arguments, evidence)
    if not arguments.provider:
        raise ContractError(
            "ADAPTER_NOT_CONFIGURED",
            "No real external provider implementation or credentials are connected.",
            20,
            "NOT_CONFIGURED",
            data={"provider": None},
        )
    missing = [
        "--{}".format(field.replace("_", "-"))
        for field in REQUIRED_FIELDS[arguments.operation]
        if not getattr(arguments, field)
    ]
    required_evidence = REQUIRED_EVIDENCE.get(arguments.operation, ())
    missing.extend(
        "evidence:{}".format(name) for name in required_evidence if name not in evidence
    )
    missing.extend(dynamic_missing)
    if missing:
        raise ContractError(
            "PRECONDITION_MISSING",
            "Required operation prerequisites are missing.",
            21,
            "BLOCKED",
            data={"missing": sorted(set(missing))},
        )
    return evidence


def build_parser():
    parser = JsonArgumentParser(prog="adapter_stub.py", add_help=False)
    parser.add_argument("operation", choices=OPERATIONS)
    for field in FIELDS:
        parser.add_argument("--{}".format(field.replace("_", "-")), dest=field)
    parser.add_argument("--evidence", action="append", default=[])
    return parser


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    operation = argv[0] if argv and argv[0] in OPERATIONS else "unknown"
    if sys.version_info < (3, 9):
        emit(
            payload(
                operation,
                "BLOCKED",
                "RUNTIME_UNSUPPORTED",
                "CPython 3.9 or later is required.",
            )
        )
        return 21
    try:
        arguments = build_parser().parse_args(argv)
        operation = arguments.operation
        evidence = validate_request(arguments)
        emit(
            payload(
                operation,
                "NOT_CONFIGURED",
                "ADAPTER_NOT_CONFIGURED",
                "No real external provider implementation is connected.",
                data={"provider": arguments.provider, "missing": []},
                evidence=sorted(evidence),
            )
        )
        return 20
    except ContractError as error:
        emit(
            payload(
                operation,
                error.status,
                error.code,
                error.summary,
                data=error.data,
            )
        )
        return error.exit_code
    except Exception:
        emit(
            payload(
                operation,
                "FAIL",
                "INVALID_ARGUMENT",
                "Arguments are invalid.",
            )
        )
        return 2


if __name__ == "__main__":
    sys.exit(main())
