# 审查工作流（Review Workflow）

## 契约

| 字段 | 内容 |
|---|---|
| 输入 | Requirement/Issue/Plan、最终差异（Diff）和 Commit、测试/CI 证据、决策、文档及发布上下文 |
| 角色 | 开发者（Developer）执行自审（Self Review）；独立评审者（Reviewer）执行正式评审 |
| 策略 | 架构（Architecture）、编码（Coding）、测试（Testing）、兼容性（Compatibility）、文档（Documentation）、Git、DoD |
| 模板 | Issue、Plan、Decision、Release |
| 输出 | 基于证据的发现、Review 结果、已修复的 Commit 和已合并到默认分支的源 Commit |

## 流程

1. 开发者完成测试和 Self Review。
2. PR 运行适用的 CI 检查。
3. 独立 Reviewer 检查正确性、架构/Plan/Requirement 符合度、兼容性、错误处理、并发、安全、性能、测试、回归风险和范围。
4. 阻塞性发现返回开发者 → 测试 → CI → 重新 Review。
5. 只有 CI 和 Review 都通过后才能 Merge；记录目标默认分支上实际的最终源 Commit。

## 门禁（Gate）

CI 必须通过，不得遗留阻塞性发现，文档影响已处理，且已合并 Commit 可被准确识别。

## 失败处理

阻塞性发现返回开发者 → 测试 → CI → 重新 Review。缺失或伪造的外部证据状态是 `NOT_CONFIGURED/BLOCKED`，不得视为批准。
