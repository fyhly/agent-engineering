---
name: verify
description: 使用真实提供方证据，按 Daily、Staging 或 Production 环境的必需检查验证已部署制品。在 deploy 之后、将环境 Gate 标记为就绪之前使用。
---

# 部署验证

## 操作

针对一次部署和一个环境使用操作 `verify`。

```text
python3 .agents/skills/infrastructure/external-adapter/scripts/adapter_stub.py verify \
  --provider <provider> --service <service> --work-item <work-item> \
  --commit <merged-source-commit> --environment <daily|staging|production> \
  --artifact-digest <sha256-digest> \
  --deployment-id <deployment-id> --release-manifest <reference>
```

阅读 `.agents/skills/infrastructure/external-adapter/SKILL.md`，只使用适配器定义的参数。不得用预期值替代不可用的观测结果。

## 必需输入与证据

- Work Item、Release Manifest、服务、环境、部署/运行 ID、源 Commit 和预期不可变 Digest。
- `.agents/policies/environment-gates.md` 定义的环境专属必需检查。
- 真实端点/提供方引用、场景预期、观测窗口和先前部署证据。
- 对于跨服务检查，提供所有受影响服务的 Digest 和发布状态。

## 安全前置条件

- 评估行为之前，确认部署/观测到的 Digest 等于 Manifest Digest。
- 执行每项适用的必需检查；使用 `NOT_APPLICABLE` 时必须给出理由，并在相关情况下提供批准/证据。
- 保护证据中的 Secret 和敏感生产数据。

## 输出数据与证据

返回汇总状态、环境、服务/部署、预期和观测到的 Digest、观测窗口，以及每项检查的名称、结果、时间戳、提供方运行/查询 ID 或 URL、测量值和已脱敏证据。

## 门禁与失败处理

- 只有每项适用的必需真实检查均已通过，且观测到的 Digest 匹配时，才返回 `PASS`。
- 真实检查失败时返回 `FAIL`，证据待定/缺失/不匹配时返回 `BLOCKED`，必需的提供方不可访问时返回 `NOT_CONFIGURED`。
- `FAIL` 进入 Troubleshooting；`BLOCKED` 和 `NOT_CONFIGURED` 停止推进。仅部署成功绝不等于验证 PASS。
- 将 Stub JSON 和退出码作为证据保留。它可以返回 `NOT_CONFIGURED`、`BLOCKED` 或输入校验 `FAIL`；绝不返回 PASS 或真实验证证据。
