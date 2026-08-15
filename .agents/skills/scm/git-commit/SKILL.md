---
name: git-commit
description: 为已验证的 Issue Worktree 创建一个有明确意图的本地 Git Commit。在适用测试和 Self Review 通过后使用；绝不 Push、创建 PR、Merge 或绕过验证。
---

# Git 提交

## 输入

- Work Item ID、Issue ID、服务、Issue Worktree 路径和预期变更范围。
- Plan、变更路径、适用测试证据和拟定的提交意图。

## 前置条件

- 阅读 `.agents/workflows/development.md`、`.agents/policies/git.md`、`testing.md` 和 `definition-of-ready.md`。
- 确认路径是 Issue Worktree、当前分支不是目标默认分支，且不存在 Merge 冲突。
- 要求适用检查具有 PASS 证据；仅在提供 Testing Policy 要求的理由时接受 `NOT_APPLICABLE`。

## 步骤

1. 检查仓库根目录、分支、状态、未暂存 Diff、已暂存 Diff 和近期提交风格。
2. 拒绝无关变更、Secret、生成的噪声文件或 Issue 范围外文件。
3. 只暂存明确的预期路径，并审查完整的已暂存 Diff。
4. 使用仓库现有惯例和可追溯的 Work Item/Issue 上下文，创建一个逻辑完整的 Conventional Commit。
5. 让已配置的提交 Hook 正常运行；失败时保留证据并进入 Troubleshooting，不得绕过 Hook。
6. 验证新 Commit Hash、主题、已提交路径、分支和剩余 Working Tree 状态。

## 结构化输出

返回一个包含以下字段的映射：

```yaml
status: COMMITTED | NO_CHANGE | BLOCKED | FAILED
work_item_id: string
issue_id: string
service: string
worktree: string
branch: string
commit: string
subject: string
committed_paths: [string]
test_evidence: [string]
remaining_changes: [string]
```

## 失败与 ASK_HUMAN

- 缺少测试证据、Worktree/分支错误、存在无关变更、冲突未解决、缺少 Git 身份或疑似存在 Secret 时，返回 `BLOCKED`。
- 返回 `FAILED` 时包含确切 Git/Hook 命令和相关输出；将可复现失败交给 Troubleshooting。
- 无法安全分离提交范围，或请求的提交会扩大 Issue 范围时，进入 `ASK_HUMAN`。

## 边界

- 不得编辑 `repos/`、暂存无关路径、提交 Secret、使用 `--no-verify` 或伪造测试证据。
- 不得 Push、Force Push、Fetch、Rebase、Amend、创建或更新 PR、Merge、打 Tag 或部署。
- 不得运行未知服务命令；只使用了解项目的测试流程产出的测试证据。
- 不得创建脚本、平台或额外 Git 抽象。
