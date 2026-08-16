---
name: maintain-docs
description: 在识别唯一事实源后更新权威项目文档。在 find-document 返回可操作的文档结果且变更已获授权后使用。
---

# 维护文档

## 输入

- 已获授权的文档变更。
- `find-document` 结果，包括分类、已搜索范围、权威路径和证据。
- 相关 Work Item、Issue、服务、代码、Decision 和关联文档。

## 执行方式

1. 阅读 `.agents/policies/documentation.md`，拒绝与其冲突的路由。
2. 遇到 `CONFLICT` 或搜索证据不完整时停止；冲突解决前不得编辑。
3. 对于 `UPDATE`，修改既有权威文档；对于 `LINK`，只添加必要引用；对于 `NO_CHANGE`，不改动文件。
4. 对于 `CREATE`，只有不存在适用的唯一事实源时，才在 Policy 指定位置创建一份文档。
5. 对于服务内部知识，将 `repos/<service>/docs/` 作为逻辑目标，但实际在 `worktrees/<work-item>/<issue>-<service>/` 下对应的 Issue Worktree 中编辑。
6. 保留历史 ADR 决策、Work Item 所有权和 Incident Postmortem 边界。
7. 将变更路径和关联文档交给 `consistency-check`；只有该只读检查通过后才可提交。

## 输出

返回：

- 结果分类；
- 权威路径和变更路径；
- 简明变更摘要和支持证据；
- 已检查或仍需审查的关联文档；
- consistency-check 输入和所有阻断项。

## 失败与 ASK_HUMAN

- 权威目标或必需 Issue Worktree 不可用时返回 `BLOCKED`。
- 新信息与产品语义、架构、公共 Contract、所有权或未解决的唯一事实源冲突时，编辑前进入 `ASK_HUMAN`。
- 返回 `NO_CHANGE` 或 `LINK`，不得创建重复正文。

## 边界

- 绝不直接写入 `repos/<service>/`。
- 绝不复制 Markdown 正文、静默覆盖冲突事实、改写历史 ADR 决策，或将 Incident Postmortem 复制到 `docs/postmortems/`。
- 不得创建平台、模板、脚本、顶层目录或 Work Item 类型。
- `consistency-check` 通过前不得提交；最终提交步骤由 Documentation Workflow 负责。
