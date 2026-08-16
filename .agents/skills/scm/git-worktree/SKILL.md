---
name: git-worktree
description: 创建、检查或安全清理归属于 Issue 的服务 Git Worktree。当已批准 Issue 需要独立 Branch 和 Issue 级开发区域，或需要检查/非强制移除该确切 Worktree 时使用。
---

# Git Worktree 管理

为一个服务创建、检查并安全清理归属于 Issue 的 Git Worktree。

## 运行时

可执行实现支持 CPython 3.9 或更高版本，且只使用 Python 标准库。这是实现兼容性声明，不是 Workspace 架构约束。

## 接口

```text
python3 scripts/worktree.py create \
  --workspace <absolute-workspace> \
  --work-item <REQ|BUG|INC|TECH|MAINT-id> \
  --issue <issue-id> \
  --service <service> \
  --base-ref <commit-or-ref>

python3 scripts/worktree.py inspect \
  --workspace <absolute-workspace> \
  --work-item <id> --issue <id> --service <service>

python3 scripts/worktree.py cleanup \
  --workspace <absolute-workspace> \
  --work-item <id> --issue <id> --service <service>
```

目标路径和 Branch 均通过规则派生，绝不接受任意路径：

```text
worktrees/<work-item>/<issue>-<service>/

REQ   -> feature/<work-item>-<issue>-<service>
BUG   -> fix/<work-item>-<issue>-<service>
INC   -> hotfix/<work-item>-<issue>-<service>
TECH  -> refactor/<work-item>-<issue>-<service>
MAINT -> chore/<work-item>-<issue>-<service>
```

每次调用都向标准输出写入且仅写入一个 JSON 结果。退出码为 `0 PASS`、`2 INVALID_INPUT`、`3 MISSING_PREREQUISITE`、`4 POLICY_OR_STATE_CONFLICT`、`5 LOCAL_OPERATION_FAILED`、`20 NOT_CONFIGURED`、`21 BLOCKED` 和 `22 REAL_EXTERNAL_CALL_FAILED`。

## 安全性与幂等性

- 源必须是位于 `repos/<service>` 的独立仓库；Skill 绝不编辑其中的服务文件。
- 验证标识符、Ref、解析后的根目录、已登记 Worktree 元数据、Branch、顶层路径和公共 Git 目录。
- 对同一个有效 Worktree 重复执行 `create` 时返回 `PASS/ALREADY_EXISTS`。
- `cleanup` 不接受任意路径，也不提供 Force 选项。遇到锁定或脏 Worktree 时拒绝执行，包括已暂存、未暂存、未跟踪和已忽略文件。
- Cleanup 只调用非强制 `git worktree remove`；绝不删除 Branch、运行 `git clean`、执行全局 Prune 或直接移除文件。
- 成功移除后重复执行 cleanup 时返回 `PASS/ALREADY_ABSENT`。不一致的过期登记会保留以供诊断，并返回冲突。

## 边界

此 Skill 不创建 Issue 或 Plan，不选择 Base Ref，不 Push Branch，不创建 PR，不删除 Branch，也不绕过失败的安全检查。
