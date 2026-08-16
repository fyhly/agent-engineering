---
name: conformance-review
description: 对 Agent Engineering Workspace 执行只读的结构化架构一致性审查。在完成 Workspace Bootstrap 之前，或修改其协议、知识布局、Work Item 结构、运行时 Git 模型或 Skill 之后使用。
---

# 架构一致性审查 Skill

对 Agent Engineering Workspace 执行只读的结构化审计。

## 接口

```text
python3 scripts/check.py check --workspace <absolute-workspace>
```

命令向标准输出写入一个 JSON 对象。`PASS/0` 表示所有自动检查均已通过；`FAIL/4` 包含阻断性发现。输入无效时返回 `2`，本地检查意外失败时返回 `5`。

## 检查项

- 确认必需的 Workspace 区域和协议文件存在，禁止的顶层目录与 `.agents/contracts/` 不存在。
- 确认只存在五种已批准的 Work Item 类型目录。
- 确认 Issue、Plan 和 Release 目录均归属于具体父 Work Item，且 Issue 与 Plan 文件名相互对应。
- 确认 `repos/` 仍是被忽略的独立 Git 仓库集合，而不是 Workspace gitlink 或 Submodule。
- 确认运行时 Worktree 路径以 Issue 为核心，并拒绝旧的仅含服务路径。
- 确认可执行 Skill 代码位于所属 Skill 的 `scripts/` 目录中。
- 确认已批准的 Documentation Maintenance、Incident、Bootstrap 和 Build Once 架构声明仍然存在。

## 边界

检查器不编辑文件、不修复违规、不推断外部系统操作成功，也不替代对产品语义的人工审查。它只报告架构一致性审查的自动化证据。
