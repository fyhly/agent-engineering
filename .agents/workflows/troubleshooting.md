# 故障排查工作流（Troubleshooting Workflow）

## 契约

| 字段 | 内容 |
|---|---|
| 输入 | 精确失败命令、相关输出、Worktree/Commit、环境、最近变更和尝试历史 |
| 角色 | 排错者（Debugger）与开发者（Developer）/测试者（Tester）配合；架构类原因由架构师（Architect）参与 |
| 策略 | 排错（Debugging）、测试（Testing）、决策（Decision-Making） |
| 模板 | 失败新建或改变 Work Item 时使用 Bug/Incident 及 Plan；否则使用现有 Issue 证据 |
| 输出 | 稳定复现、问题分类、已验证假设、根因、回归测试、修复验证或决策请求 |

## 流程

```text
DETECTED → COLLECTING_EVIDENCE → REPRODUCING → CLASSIFYING
→ FORMING_HYPOTHESIS → VALIDATING_HYPOTHESIS → ROOT_CAUSE_FOUND
→ CREATING_REGRESSION_TEST（适用时）→ FIXING
→ VERIFYING → REGRESSION_TESTING → RESOLVED
```

记录失败命令、相关错误和第一个可操作的失败。复现并缩小范围，完成分类，每次只验证一个主要假设。Bug/Incident 回归测试应在修复前失败。先验证原始失败，再逐层扩大验证范围。

严禁删除/跳过测试、弱化断言、隐藏错误、吞掉异常或放大超时来制造通过假象。对同一根因进行三次有意义的假设验证或修复尝试后，应返回 `NEEDS_DECISION`，并提供证据、已排除项、尝试历史、最可能原因和建议。

## 门禁（Gate）

只有原始失败已验证通过、所有适用的相关验证仍通过，且证据绑定最终 Commit 或环境状态时，问题才算解决。

## 失败处理

假设被否定后返回证据收集/复现步骤。尝试预算耗尽、缺少授权或修复不安全时，带上所需决策上下文进入 `NEEDS_DECISION/ASK_HUMAN`。
