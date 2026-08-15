---
name: troubleshooting
description: 通过证据、复现、逐个验证假设、回归测试和有限尝试预算，诊断并解决开发、测试、CI、Review、部署或环境失败。
---

# 故障排查

## 输入

- 失败的确切命令、相关输出、环境、Issue Worktree 和源 Commit。
- Issue/Plan/Test Plan、近期变更、依赖，以及之前的假设或修复尝试。

## 前置条件

- 阅读 `.agents/workflows/troubleshooting.md`、`.agents/policies/debugging.md` 和 `testing.md`。
- 编辑前保留原始证据，并确认所有修复都在获授权的 Issue Worktree 中进行。
- 统计针对疑似根因已进行的有效假设或修复尝试次数。

## 步骤

1. 捕获确切失败和第一处可操作错误；复现失败，并将范围缩小到最小且稳定的场景。
2. 对失败分类；形成假设前，检查环境、依赖、相关代码和近期变更。
3. 提出一个可证伪的根因假设和一个最小实验；只运行该实验并记录结果。
4. 重复上述过程，但针对同一疑似根因不得超过三次有效假设或修复尝试。
5. 根因获得证据支持后，添加适用的 Bug/Incident 回归测试；可行时证明它在修复前会失败。
6. 应用范围内最小修复，先验证原失败，再调用 `testing/test-execution` 执行必需的分层回归检查。
7. 记录剩余风险；只有验证通过后，才把控制权交还 Developer/Tester。

## 结构化输出

返回一个包含以下字段的映射：

```yaml
status: RESOLVED | NEEDS_DECISION | BLOCKED
classification: string
failing_command: string
first_actionable_error: string
reproduction: [string]
hypotheses:
  - {attempt: integer, hypothesis: string, experiment: string, evidence: [string], result: string}
root_cause: string
regression_test:
  path: string
  failed_before_fix: boolean
  evidence: [string]
fix_paths: [string]
verification: [{command: string, result: string, evidence: [string]}]
remaining_risk: [string]
```

## 失败与 ASK_HUMAN

- 无法复现或检查失败/必需环境时返回 `BLOCKED`；包含缺失证据和下一项安全动作。
- 完成三次有效假设或修复尝试后，返回 `NEEDS_DECISION` 并进入 `ASK_HUMAN`，同时提供证据、已排除项、尝试记录、可能原因、建议和实施影响。
- 遇到产品歧义、范围扩大、重大 Contract/架构变更或生产风险权衡时，更早进入 `ASK_HUMAN`。

## 边界

- 不得编辑 `repos/`、同时进行无关修复，或更改超出 Issue 授权范围的公共行为。
- 不得删除/跳过测试、弱化断言、隐藏错误、吞掉异常、接受 Snapshot 或扩大 Timeout。
- 不得编造复现结果、根因、外部证据或修复前回归测试结果。
- 除非由另一个已授权 Workflow 调用，否则不得部署、回滚或操作生产环境。
