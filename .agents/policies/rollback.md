# 回滚策略（Rollback Policy）

每份涉及部署的 Plan 和 Release 都必须定义触发条件、负责人、服务顺序、数据 / Migration 约束、目标 Artifact 和验证方式。

Rollback 必须使用已明确且此前有效的 Artifact，并遵守 Contract / DB 兼容性。在 Health、Smoke、Error / Metrics 和适用的业务检查通过前，不得宣称回滚成功。如果无法安全回滚，或回滚会产生显著的产品 / 数据风险，必须停止并进入 `ASK_HUMAN`。
