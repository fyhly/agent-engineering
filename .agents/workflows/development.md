# 开发工作流（Development Workflow）

## 契约

| 字段 | 内容 |
|---|---|
| 输入 | 已达到 `READY` 的 Issue、对应 Plan/测试计划（Test Plan）、明确的基准引用（base ref）、仓库基准和服务指令 |
| 角色 | 开发者（Developer），由测试者（Tester）支持；涉及文档影响时由文档维护者（Documenter）参与 |
| 策略 | 编码（Coding）、Git、测试（Testing）、服务边界（Service Boundary）、文档（Documentation）、DoD |
| 模板 | Issue、Plan |
| 输出 | Issue Branch/Worktree、范围内的代码和测试、本地证据、文档处理结果及可提交 PR 的 Commit |

## 前置条件

Work Item 和 Issue 已满足就绪定义。

## 流程

1. 使用 `scm/git-worktree` 基于明确的 base ref 创建 `worktrees/<work-item>/<issue>-<service>/`。
2. 仅实现 Issue Plan 范围，并在同一变更中更新测试。
3. 运行构建（Build）、静态检查（Lint）、单元测试（Unit）、服务集成测试（Service Integration）及其他适用的本地检查。
4. 失败时进入排错流程；通过时执行自我评审。
5. 有意识地创建提交，并将 Issue 分支交接给 PR、CI 和评审流程。

## 门禁（Gate）

不得包含无关变更，不得直接写入 `repos/`，且必须为 Issue 最终 Commit 提供完整的本地证据。

## 失败处理

任何构建、测试或工具失败都进入 Troubleshooting。对范围、产品、架构或公共契约（Contract）存在歧义时，停止受影响的变更并进入 `ASK_HUMAN`。
