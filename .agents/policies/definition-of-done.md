# 完成定义（Definition of Done）

## Issue 完成

验收标准和 Plan 已完成；代码与测试通过；具备适用的单元、集成、契约、E2E、回归和场景测试证据；自我评审、CI 和独立评审均通过；PR 已合并；文档影响已处理。

## Work Item 完成

所有必需 Issue 均已完成；总体 Plan 和依赖关系已完成；所需文档 / ADR 已更新；适用的环境 Gate 均通过；涉及部署的 Work Item 已完成生产验证。严重 Incident 还必须满足其 Postmortem 规则。

状态为 `BLOCKED`、`NOT_CONFIGURED` 或缺少真实证据时，不得标记为 `DONE`。不涉及部署的检查只有在记录理由后才可以标记为 `NOT_APPLICABLE`。
