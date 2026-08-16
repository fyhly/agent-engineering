# 文档策略（Documentation Policy）

本文档是文档维护（Documentation Maintenance）的权威路由策略。

| 内容 | 唯一事实源（Source of Truth） |
|---|---|
| 系统事实 | `docs/system/` |
| 总体架构 | `docs/architecture/` |
| 详细设计 | `docs/design/` |
| 讨论中的提案 | `docs/rfcs/` |
| 已接受的重要决策 | `docs/adr/` |
| 测试规范 | `docs/testing/` |
| 运维操作 | `docs/runbooks/` |
| Work Item 上下文 | `work/<type>/<id>/` |
| 单服务内部知识 | `repos/<service>/docs/`，实际修改在该服务的 Issue Worktree 中完成 |
| Incident 事故复盘正文 | `work/incidents/<id>/postmortem.md` |

## 规则

人类可读内容默认使用中文，包括标题、正文、表格说明、角色职责和流程描述。文件名、路径、命令、代码、Schema 字段、协议状态及外部固有标识必须保持原值，不做机械翻译。

创建前必须先搜索。优先更新已有的权威文档，其他位置只添加链接；只有搜索全部适用位置且确认不存在权威来源后，才可以创建新文档。不得维护内容重复的 Markdown 正文。只有在面向特定读者且提供独立价值时，才允许编写简短摘要，并且必须链接到权威正文。

不得直接写入 `repos/`、改写历史 ADR 决策、把 Incident Postmortem 复制到 `docs/postmortems/`，或把 Work Item 上下文迁移到全局文档。如果 `docs/system/` 与代码不一致，必须通过 `repos/` 验证：已证实的事实偏差可以修正；涉及产品语义、所有权、Contract、架构或无法解决的权威来源冲突时，必须进入 `ASK_HUMAN`。

证据必须包含搜索范围、选定的权威路径及理由、支持结论的代码 / Decision、变更路径和一致性检查结果。未解决的冲突状态是 `BLOCKED`，不能仅作为警告处理。
