---
name: consistency-check
description: 在提出文档变更后，验证文档路由、唯一性、链接和事实一致性。在提交 Documentation Maintenance 变更之前使用。默认只读。
---

# 一致性检查

## 输入

- 拟变更路径和 Diff。
- `find-document` 结果和 `maintain-docs` 摘要。
- `.agents/policies/documentation.md`、相关文档、代码和 Decision 证据。

## 执行方式

1. 验证每条变更路径都符合 Documentation Policy 以及 Work Item 或服务所有权规则。
2. 搜索重复正文和相互竞争的唯一事实源。
3. 将变更后的声明与相关文档、当前代码、已接受 Decision、链接和引用路径进行比较。
4. 验证服务文档是在其 Issue Worktree 中变更，历史 ADR 决策得到保留，且 Incident Postmortem 内容未复制到 `docs/postmortems/`。
5. 将结果分类为 `PASS`、`FAIL`、`BLOCKED`、`ASK_HUMAN`，或有充分理由的 `NOT_APPLICABLE`。

## 输出

返回：

- 总体结果；
- 已检查范围和变更路径；
- 路由、重复、链接和事实一致性发现；
- 每项阻断性发现的证据；
- 需要后续处理的确切文件或决策。

## 失败与 ASK_HUMAN

- 普通文档漂移或断链可通过维护修正时，返回 `FAIL` 并提供可操作路径。
- 无法检查必需证据时返回 `BLOCKED`。
- 遇到产品、架构、公共 Contract、所有权或未解决的唯一事实源冲突时，进入 `ASK_HUMAN`。
- 只有同时提供已检查范围和明确理由时，才使用 `NOT_APPLICABLE`。

## 边界

- 保持只读：不得编辑、创建、移动、提交或删除文件。
- 不得为了让检查通过而弱化发现。
- 不得将 Mock、不可用的外部证据或未经检查的位置视为一致性证明。
- 不得引入平台、模板、脚本、顶层目录或 Work Item 类型。
