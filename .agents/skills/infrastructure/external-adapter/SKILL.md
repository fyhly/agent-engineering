---
name: external-adapter
description: 在不联系提供方的情况下，校验外部 SCM、CI、制品、交付、可观测性和诊断数据库操作的前置条件。用于验证适配器 Contract，或在真实外部集成接入前如实报告 NOT_CONFIGURED/BLOCKED。
---

# 外部适配器

运行随附 Stub，校验操作输入和安全证据。Stub 不进行网络访问、文件访问、子进程执行或外部变更。它绝不返回 `PASS`。

```bash
python3 .agents/skills/infrastructure/external-adapter/scripts/adapter_stub.py \
  <operation> <explicit-flags> [--evidence KEY=REFERENCE ...]
```

支持的操作为 `pr-create`、`ci-status`、`artifact-build`、`deploy`、`verify`、`rollback`、`production-check`、`log-query`、`metrics-query`、`trace-query` 和 `db-query`。

只使用以下显式参数：

```text
--provider --repository --service --work-item --issue --head --base
--commit --default-branch --pr-id --ci-run-id --artifact-digest
--release-manifest --environment --deployment-id --approval-id --reason
--query --start-time --end-time --trace-id --database --evidence
```

| 操作 | 必需字段 | 必需证据 |
|---|---|---|
| `pr-create` | repository, work-item, issue, head, base, full commit | `local-gate`, `self-review` |
| `ci-status` | repository, full commit, pr-id | 无 |
| `artifact-build` | repository, service, default-branch, full commit | `merged`, `ci-pass`, `review-pass` |
| `deploy` | service, work-item, full commit, environment, Artifact Digest, release-manifest | `artifact-recorded`；Daily 还需 `local-gate`；Staging 还需 `daily-gate`；Production 还需 `staging-gate` 和 approval-id |
| `verify` | service, work-item, full commit, environment, Artifact Digest, deployment-id, release-manifest | 无 |
| `rollback` | service, environment, Artifact Digest, deployment-id, release-manifest, reason | `rollback-plan`；Production 还需 `rollback-authorized` 和 approval-id |
| `production-check` | service, `production`, Artifact Digest, deployment-id, release-manifest, approval-id | `production-deploy`, `staging-gate` |
| `log-query` / `metrics-query` | service, environment, query, start-time, end-time | 无 |
| `trace-query` | service, environment, trace-id, start-time, end-time | 无 |
| `db-query` | service, environment, database, query | `read-only-query` |

Stub 特意不提供文本帮助路径：包括 `--help` 在内的未知参数均遵循相同的单 JSON `FAIL/2` Contract。将此 Skill 作为权威 CLI 参考。

证据值必须是指向真实记录的不透明引用，不得是 Secret 或内联编造输出。Stub 校验证据名称，但绝不回显证据值。

| 结果 | 退出码 | 含义 |
|---|---:|---|
| `NOT_CONFIGURED` | `20` | 不存在真实提供方实现或凭据；可以省略 `--provider` |
| `BLOCKED` | `21` | 缺少必需字段、Gate、Merge 记录或 Production 批准 |
| `FAIL` | `2` | 参数、Commit、Digest、时间戳、引用或证据格式无效 |

退出码 `22` 保留给未来接入真实提供方后的 `REAL_EXTERNAL_CALL_FAILED`。当前无提供方 Stub 绝不会进行该调用。

校验顺序是有意设计的：提供的格式无效时返回 `FAIL`；缺少提供方/凭据时，按 External Truthfulness 要求返回 `NOT_CONFIGURED`；存在提供方选择器但缺少安全字段或证据时返回 `BLOCKED`。Stub 始终不会执行或声称已执行外部操作。

Production 部署要求使用同一个不可变 `sha256` 制品 Digest、`staging-gate` 证据和明确的批准 ID。此 Stub 不提供 Emergency 绕过方式。

实现要求 CPython 3.9 或更高版本，且只使用 Python 标准库。此运行时兼容性声明不是架构约束。

使用以下命令运行 Contract 测试：

```bash
python3 -B -m unittest discover \
  -s .agents/skills/infrastructure/external-adapter/scripts \
  -p 'test_*.py'
```
