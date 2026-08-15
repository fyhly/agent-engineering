# 文档维护工作流（Documentation Workflow）

## 契约

| 字段 | 内容 |
|---|---|
| 输入 | 文档意图或影响、Work Item/Issue/Plan/差异（Diff）、代码和测试证据、现有文档及已接受的决策 |
| 角色 | 文档维护者（Documenter）；分析者、开发者、测试者或评审者也可承担该角色 |
| 策略 | 文档策略（Documentation）是唯一路由依据；冲突按决策策略（Decision-Making）处理 |
| 模板 | 现有规范文档；只有在对应文档类型适用时才使用 ADR/Postmortem/Work Item 模板 |
| 输出 | 搜索证据、规范路径、更新/链接/创建结果、变更路径、一致性结果和决策请求 |

## 触发条件

当用户要求记录、沉淀、编写或更新项目知识，或其他 Workflow 发现文档影响时触发。

## 流程

```text
内容分类
→ 查找现有唯一事实源
→ 优先更新现有文档
→ 更新
→ 检查关联文档
→ 一致性审查
→ Commit
```

1. 将 `policies/documentation.md` 作为唯一路由依据，创建文件前必须运行 `documentation/find-document`。
2. 将结果分类为 `UPDATE`、`CREATE`、`LINK`、`NO_CHANGE` 或 `CONFLICT`。
3. 使用 `documentation/maintain-docs`，然后运行只读的 `documentation/consistency-check`。
4. 记录已搜索范围、规范路径、变更路径、证据和检查结果。

## 门禁（Gate）

仅当路由正确、不存在重复正文、链接及关联事实一致，且没有未解决冲突时才能通过。`NOT_APPLICABLE` 必须记录理由和已检查范围。

## 失败处理

普通文档漂移返回维护步骤。产品、架构、契约（Contract）、归属或未解决的唯一事实源冲突进入 `ASK_HUMAN`；一致性检查失败必须在 Commit 前修复并重新运行。
