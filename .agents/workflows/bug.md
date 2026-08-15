# 缺陷工作流（Bug Workflow）

## 契约

| 字段 | 内容 |
|---|---|
| 输入 | 实际行为与预期行为、环境、影响、复现证据和受影响代码 |
| 角色 | 分析者（Analyst）→ 排错者（Debugger）→ 规划者（Planner）→ 开发者（Developer）/ 测试者（Tester）→ 评审者（Reviewer） |
| 策略 | 排错（Debugging）、测试（Testing）、Git、兼容性（Compatibility）、DoR、DoD |
| 模板 | Bug、Issue、Plan、Decision、Release |
| 输出 | 复现结果、根因、Issue/Plan 对、回归测试（Regression Test）、修复及验证证据 |

## 流程

1. 记录实际行为与预期行为、环境、影响、命令和证据。
2. 稳定复现并将失败范围缩小到最小。
3. 修改实现前先确定根因。
4. 为受影响服务创建 Issue，并为每个 Issue 创建一份 Plan。
5. 在可行时添加回归测试，并证明它在修复前会失败。
6. 在 Issue Worktree 中修复，先验证原始失败，再分层运行相关测试。
7. 自审（Self Review）→ PR → CI → 评审者 → 合并（Merge）→ 适用的环境推进与验证。

## 门禁（Gate）

只有记录了根因、建立了回归保护，且适用的 DoD 证据通过后，Bug 才能完成。

## 失败处理

无法复现的失败应保持 `BLOCKED` 并附上证据。测试、CI、Review、部署或验证失败时进入故障排查（Troubleshooting）；产品或架构语义不明时进入 `ASK_HUMAN`。
