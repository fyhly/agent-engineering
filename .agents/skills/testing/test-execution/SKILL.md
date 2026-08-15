---
name: test-execution
description: 发现并运行服务真实的项目原生 Build、Lint 和测试命令，同时生成结构化证据。用于本地 Issue 验证或适用测试层级；绝不猜测命令、跳过失败或弱化测试。
---

# 测试执行

## 输入

- Work Item 和 Issue ID、服务、Issue Worktree、Plan/Test Plan，以及请求的验证范围。
- 可选的已知命令、其文档来源和必需环境信息。

## 前置条件

- 阅读 `.agents/workflows/development.md` 和 `.agents/policies/testing.md`；失败时使用 `.agents/workflows/troubleshooting.md`。
- 选择命令前，阅读适用服务的 `AGENTS.md`、README、构建 Manifest、任务文件和 CI 配置。
- 确认必需依赖和环境可用；不得把缺少提供方视为 PASS。

## 步骤

1. 从既有项目指令、构建文件、Package Script 或 CI 中发现命令；记录每条命令的来源。
2. 将 Issue Test Plan 映射到适用的 Build、Lint、Unit、Service Integration、Contract、Cross-Service Integration、E2E、Regression 和 Scenario 检查。
3. 先在 Issue Worktree 中运行最小相关检查，再仅按 Plan 和 Policy 要求逐层扩大范围。
4. 捕获每条确切命令、工作目录、测试层级、退出码、相关输出和产出证据。
5. 失败时保留第一处可操作错误，并交给 `diagnostics/troubleshooting`；不得修改测试以继续推进。
6. 只有同时记录已检查范围和明确理由时，才使用 `NOT_APPLICABLE`。

## 结构化输出

返回一个包含以下字段的映射：

```yaml
status: PASS | FAIL | BLOCKED | NOT_APPLICABLE
work_item_id: string
issue_id: string
service: string
worktree: string
source_commit: string
commands:
  - {level: string, command: string, source: string, exit_code: integer,
     result: PASS | FAIL, evidence: [string]}
first_failure:
  command: string
  error: string
not_applicable: [{level: string, reason: string}]
next_action: string
```

## 失败与 ASK_HUMAN

- 找不到权威命令，或必需依赖、凭据、服务或环境不可用时，返回 `BLOCKED`。
- 任何真实命令失败时返回 `FAIL`，并携带确切证据交给 Troubleshooting。
- 预期行为或验收标准含糊时进入 `ASK_HUMAN`；不得仅因测试失败就询问用户。

## 边界

- 未经授权，不得编造或包装服务命令、接受 Snapshot、重写源码/测试、安装依赖或更改环境配置。
- 绝不得删除或跳过失败、弱化断言、隐藏错误、吞掉异常，或扩大 Timeout 以获得 PASS。
- 不得把外部或不可用检查报告为已执行。
- 只允许常规且被忽略的测试/构建产物；将意外的已跟踪文件变更作为失败证据报告。
