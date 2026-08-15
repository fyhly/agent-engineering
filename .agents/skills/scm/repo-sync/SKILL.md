---
name: repo-sync
description: 检查或安全同步 Workspace repos 区域下的一个独立服务基准 Clone。在代码影响分析或创建 Issue Worktree 之前，且确切仓库和默认 Branch 已知时使用。
---

# Repo 同步

同步 `repos/<service>/` 下某个服务的干净基准 Clone。此 Skill 绝不创建 Git Submodule，也绝不读取或写入 `worktrees/`。

## 运行时

随附实现要求 CPython 3.9 或更高版本，且只使用 Python 标准库和系统 `git` 可执行文件。这是实现兼容性要求，不是 Workspace 架构规则。

## 接口

两个操作都要求提供预期仓库和默认分支，以便拒绝错误 Remote 或 Branch，而不是静默采用它们。

```bash
python3 .agents/skills/scm/repo-sync/scripts/repo_sync.py inspect \
  --workspace /absolute/workspace \
  --service order-service \
  --repository git@example.com:team/order-service.git \
  --default-branch main

python3 .agents/skills/scm/repo-sync/scripts/repo_sync.py sync \
  --workspace /absolute/workspace \
  --service order-service \
  --repository git@example.com:team/order-service.git \
  --default-branch main
```

`inspect` 是只读操作。它校验独立仓库、`origin`、已检出分支和干净 Working Tree，然后报告本地 `HEAD` 是否匹配当前远程跟踪 Ref。

`sync` 按以下方式执行：

1. `repos/<service>/` 不存在时 Clone 请求的默认分支。
2. 否则拒绝脏 Working Tree、Remote 不匹配、Branch 不匹配、仅存在于本地的 Commit 或历史分叉。
3. Fetch `origin` 并 Fast-forward 到 `origin/<default-branch>`。
4. Clone 已指向 Fetch 到的 Commit 时返回 `unchanged`。

此 Skill 绝不 Reset 历史、强制更新 Branch、移除本地内容，或删除部分失败的 Clone。

## 结果 Contract

每个操作都向标准输出写入且仅写入一个 JSON 对象。Git 输出会被捕获；失败信息中的含凭据仓库输入会被脱敏。

```json
{
  "schema_version": 1,
  "skill": "scm/repo-sync",
  "operation": "sync",
  "status": "PASS",
  "code": "OK",
  "summary": "Repository synchronized.",
  "data": {
    "action": "unchanged",
    "service": "order-service",
    "path": "/workspace/repos/order-service",
    "default_branch": "main",
    "head": "<commit>",
    "remote_head": "<commit>",
    "ahead": 0,
    "behind": 0,
    "in_sync": true,
    "clean": true
  },
  "evidence": []
}
```

| 退出码 | 含义 |
|---:|---|
| `0` | 检查有效，或同步成功/幂等完成 |
| `2` | 参数、服务标识符或分支名称无效 |
| `3` | 缺少 Workspace、`repos/`、仓库或远程分支 |
| `4` | 安全冲突：路径越界、脏 Working Tree、Remote/Branch 错误或历史分叉 |
| `5` | Git 不可用，或真实 Clone/Fetch/Fast-forward/校验命令失败 |

## 测试

测试使用临时本地仓库，绝不需要网络访问：

```bash
python3 -B -m unittest discover \
  -s .agents/skills/scm/repo-sync/scripts \
  -p 'test_*.py'
```
