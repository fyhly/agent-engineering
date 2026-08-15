# Repository Baselines

`repos/<service>/` 保存各微服务的真实代码和默认分支基准视图，用于代码搜索、影响分析、验证系统文档及读取服务内部规则。

每个 `repos/<service>/` 都是拥有自身 `.git`、Remote、历史、Branch、PR、CI/CD、测试和内部文档的独立 Git Repository。它们不是 Git Submodule，Workspace 只把独立仓库组织在统一目录中，不改变 Git 边界，也不把它们组成 Monorepo。

默认禁止在 `repos/<service>/` 中进行 Work Item 开发。真实修改必须从明确基准 Commit 创建 Issue Branch，并在 `worktrees/<work-item-id>/<issue-id>-<service>/` 中完成。系统文档用于定位候选服务，最终影响范围必须由这里的真实代码确认。

当前没有已登记服务；不要创建空服务目录或虚构仓库来填充结构。
