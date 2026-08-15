# Agent Engineering Workspace 指令

## 1. 总体原则

本仓库采用统一的 Agent Engineering Workspace 研发模式。

本项目的总体架构与设计基线是：

`docs/architecture/agent-engineering-workspace.md`

开始任何研发任务前，必须先完整阅读并理解该文档。

不得为了实现方便而擅自：

- 改变已经确定的目录结构；
- 删除设计中要求的流程或能力；
- 新增设计中没有定义的顶层概念；
- 将 `repos/` 改造成 Monorepo；
- 直接在 `repos/<service>/` 中进行需求开发；
- 绕过测试、Review、CI 或环境 Gate；
- 将重大产品或架构决策自行拍板。

如果实现与设计基线存在冲突，必须停止相关实现并向用户说明冲突，而不是自行选择另一套架构。

### Bootstrap 例外

首次建立 Agent Engineering Workspace 自身机制属于 Bootstrap。

Bootstrap 不要求先调用尚未实现的 Work Item、Issue、Plan 自动化或服务 Worktree，但必须：

- 仅修改 Workspace 根规则、`.agents/`、`docs/`、`work/`，以及 `repos/` / `worktrees/` 的 Workspace 说明文件和必要 Skill；
- 不修改 `repos/<service>/` 中的业务代码；
- 使用独立 Bootstrap Branch；
- 完成测试、Self Review、独立 Review 和 Architecture Conformance Review；
- 对未连接的外部系统如实报告 `NOT_CONFIGURED` 或 `BLOCKED`。

Workspace 机制可用后，普通研发工作恢复完整 Work Item 流程。

---

## 2. Agent 工作规则

项目级 Agent 规则位于：

`.agents/`

目录职责：

- `.agents/workflows/`：定义工作项从开始到完成的流程。
- `.agents/policies/`：定义必须遵守的工程规则、边界、完成标准和环境 Gate。
- `.agents/roles/`：定义不同 Agent 角色的职责。
- `.agents/templates/`：定义 Requirement、Issue、Plan、Decision、ADR 等产物格式。
- `.agents/skills/`：定义 Agent 可复用的具体执行能力。

执行当前任务时，应读取当前阶段相关的 Workflow、Policy、Role、Template 和 Skill。

不要一次性无差别加载全部内容，但所有适用于当前任务的强制 Policy 必须遵守。

---

## 3. 系统全局知识

系统级知识位于：

`docs/system/`

在分析 Requirement、Bug、Incident、Tech Debt 或 Maintenance 前，优先读取：

1. `docs/system/services.yaml`
2. `docs/system/dependencies.yaml`
3. `docs/system/environments.yaml`
4. `docs/system/domains/`
5. 相关 `docs/architecture/`
6. 相关 `docs/design/`
7. 相关 `docs/adr/`

这些文件用于建立整个微服务系统的全局视角，包括：

- 系统有哪些服务；
- 每个服务负责什么；
- 每个服务对应哪个 Git 仓库；
- 服务属于哪个业务领域；
- 服务拥有的数据和能力；
- 服务提供哪些 API / Event；
- 服务之间如何依赖；
- 当前有哪些环境；
- 已经存在的重要架构决策。

系统文档提供全局视角，但真实代码实现必须以 `repos/` 中的仓库为事实依据。

因此影响分析必须经过两步：

`docs/system/` 初步定位候选服务  
→ `repos/` 检查真实代码  
→ 最终确认实际影响范围

不得仅依据服务名称或文档猜测修改范围。

---

## 4. Work Item

所有研发工作统一抽象为 Work Item。

支持以下类型：

- Requirement：新需求或能力建设。
- Bug：普通缺陷。
- Incident：线上故障或生产事故。
- Tech Debt：技术债。
- Maintenance：依赖升级、配置维护、工程维护等工作。

Work Item 位于：

`work/<type>/<work-item-id>/`

一个 Work Item 应聚合自己的全部上下文，包括：

- 原始输入；
- 分析结果；
- 人机决策记录；
- 状态；
- Issues；
- Plans；
- Release 信息；
- Incident 特有的 Investigation / Mitigation / Postmortem 等信息。

不得创建全局 `issues/`、`plans/` 或 `releases/` 目录。

Issue 和 Plan 必须归属于对应 Work Item。

---

## 5. Multi-Repo 模型

所有微服务 Git 仓库统一位于：

`repos/<service>/`

每个服务仍然是独立 Git Repository，必须保留自己的：

- Git 历史；
- Remote；
- Branch；
- Pull Request；
- CI/CD；
- 服务内部文档；
- 服务内部测试。

Workspace 不使用 Git Submodule 管理 `repos/` 或 `worktrees/`。`repos/<service>/` 是独立 Clone；外层 Workspace Git 不跟踪其中的服务代码，也不把它登记为 gitlink。

`repos/` 的主要职责是：

- 为 Agent 提供整个系统的真实代码视图；
- 作为默认分支 / 基准代码参考；
- 用于需求影响分析和代码搜索。

默认情况下，不得直接在 `repos/<service>/` 中进行 Work Item 的功能实现。

实际开发必须使用：

`worktrees/<work-item-id>/<issue-id>-<service>/`

最小开发隔离单元是 Issue。每个 Issue 必须拥有一一对应的 Plan、Branch、Git Worktree 和 PR。

同一 Work Item 可以针对同一个 Service 拆出多个独立 Issue；它们不得共享 Branch、Worktree 或 PR。

并行 Agent 不得共享同一个可写 Working Tree。

---

## 6. 需求与影响分析

处理 Requirement 时：

1. 阅读 Requirement。
2. 阅读系统全局知识。
3. 提取目标、范围、约束和验收标准。
4. 识别候选受影响服务。
5. 检查 `repos/` 中的真实代码验证候选服务。
6. 确定最终受影响服务。
7. 识别跨服务依赖、API/Event Contract、实现顺序和发布顺序。
8. 发现信息缺失或重大决策时，按决策规则处理。
9. 自动生成服务级 Issue。
10. 自动生成跨服务总体 Plan 和各 Issue 的实施 Plan。
11. 必要时创建或引用 Design / RFC / ADR。
12. 只有达到 Definition of Ready 后才允许进入实现阶段。

Requirement 不是一个超级 Issue。

跨多个服务的需求必须拆成可独立开发、测试和 Review 的服务级 Issue，并维护依赖关系。

---

## 7. 决策规则

Agent 不得把普通工程细节全部抛给用户。

优先通过以下信息自行判断：

1. 总体架构设计；
2. `.agents/policies/`；
3. `docs/system/`；
4. `docs/architecture/`；
5. `docs/design/`；
6. `docs/adr/`；
7. 现有仓库代码和项目惯例。

### 可以自主决定

包括但不限于：

- 变量、函数和私有类型命名；
- 普通代码组织；
- 单元测试结构；
- 小范围重构；
- 与现有工程惯例一致的实现细节；
- 不改变外部语义的错误处理细节。

### 可以决定但需要记录

对于具有一定长期影响、但未达到重大架构决策级别的技术选择，可以自主选择合理方案；必要时通过 ADR 记录。

### 必须询问用户

包括但不限于：

- 产品行为存在多种合理解释；
- Requirement 或 Acceptance Criteria 相互冲突；
- 需要扩大或改变原需求 Scope；
- Breaking Change；
- 重大公共 API / Event Contract 改变；
- 核心数据模型或核心架构改变；
- 引入新的关键基础设施；
- 存在明显成本、安全或生产风险权衡；
- 设计基线与实际实现发生无法自行消解的冲突；
- 所需关键信息无法安全推断。

询问用户时不得只说“我不确定”。

必须提供：

- 需要决策的问题；
- 背景和已知事实；
- 可选方案；
- 各方案 Trade-off；
- 推荐方案；
- 推荐理由；
- 不同选择对实现的影响。

---

## 8. 开发与测试

达到 Definition of Ready 后：

1. 为每个待实现 Issue 创建独立 Branch + Worktree。
2. 在 Worktree 中实现代码。
3. 同步编写或更新测试。
4. 运行相关测试。
5. 失败时进入 Troubleshooting Workflow。
6. 测试通过后执行 Self Review。
7. 创建 Commit / Push / PR。
8. 进入 CI Loop。
9. CI 通过后进入 Reviewer Agent Review。
10. Review 有 Blocking 问题时修复并重新测试、CI、Review。
11. CI 和 Review 通过后 Merge，并以进入目标默认分支的最终 Source Commit 执行一次权威 Artifact Build。
12. 全部通过后进入环境推进流程。

Task 的完成定义必须包含 Implementation + Tests。

不得把“写测试”默认拆成与实现完全分离、由另一个阶段补做的任务。

---

## 9. Troubleshooting

任何开发、测试、CI、Review、部署或环境验证失败，都必须按照 Troubleshooting Workflow 排查。

核心原则：

1. 失败后先收集证据，不立即盲目修改代码。
2. 记录失败命令和相关错误输出。
3. 优先识别第一处有意义的根因错误。
4. 尽可能稳定复现。
5. 缩小到最小失败范围。
6. 对问题进行分类。
7. 建立明确的根因假设。
8. 一次验证一个主要假设。
9. Bug 修复优先添加 Regression Test。
10. 确认 Regression Test 在修复前能够失败。
11. 修复后先验证原失败测试。
12. 再运行相关测试、模块测试、集成测试以及完整必要验证。
13. 无法解决且达到规定调试预算时，才进入 NEEDS_DECISION / ASK_HUMAN。

严禁通过以下方式制造“绿色测试”：

- 删除失败测试；
- Skip 失败测试；
- 弱化断言；
- 吞掉异常；
- 隐藏错误；
- 通过不合理增加 Timeout 掩盖真实问题。

---

## 10. Review 与 CI

Developer Agent 必须执行 Self Review。

正式 Review 应尽量由未参与该实现的 Reviewer Agent 执行。

Reviewer 重点检查：

- 正确性；
- 架构一致性；
- Requirement / Plan 符合度；
- API/Event Compatibility；
- 错误处理；
- 并发问题；
- 安全问题；
- 性能风险；
- 测试质量；
- 回归风险；
- 是否存在不必要的 Scope 扩张。

Review 发现 Blocking 问题后：

Review  
→ Developer 修复  
→ Tests  
→ CI  
→ Re-review

CI 失败后：

CI  
→ 收集失败证据  
→ Diagnose  
→ Fix  
→ Local verification  
→ Push  
→ CI again

CI 未通过时不得进入后续发布流程。

---

## 11. 环境推进

环境固定为：

`Local → Daily → Staging → Production`

环境推进必须通过明确 Gate，而不是由 Agent 主观判断“看起来可以”。

### Local

用于：

- 编码；
- Unit Test；
- Service Integration Test；
- Build；
- Lint；
- 本地相关验证。

Local 和 PR CI 中的 Build 是验证构建，不是可向环境推进的权威 Artifact；权威 Artifact 只在 Merge 后从目标默认分支最终 Source Commit 构建一次。

### Daily

用于：

- 多服务联调；
- Contract Test；
- Integration Test；
- Requirement Scenario Test；
- 日常集成验证。

### Staging

用于：

- 接近生产的部署验证；
- Smoke Test；
- E2E；
- Regression；
- Compatibility；
- 发布和回滚方案验证。

### Production

默认必须经过人工批准。

Production 部署本身可以自动执行，但部署授权默认由人完成。

发布后必须执行生产验证，不能将“部署成功”等价于“Work Item 完成”。

同一构建产物应遵守：

`Build Once → Promote Same Artifact`

权威构建顺序固定为：

`PR → CI → Review → Merge → 目标默认分支最终 Source Commit → Build Once → Artifact`

Daily、Staging、Production 只推进该 Artifact 的同一 Digest。

不得在 Daily、Staging、Production 分别重新构建不同产物后宣称它们等价。

---

## 12. Incident

线上问题必须使用 Incident Workflow，而不是硬塞进 Requirement Workflow。

核心流程：

Detection  
→ Triage  
→ Impact Assessment  
→ Investigation  
→ 必要时 Mitigation / Hotfix  
→ Stable  
→ Root Cause Analysis  
→ Fix Plan  
→ Code + Regression Test  
→ PR + CI + Review  
→ Release  
→ Production Verification  
→ Resolved

严重 Incident 完成后应根据规则生成 Postmortem。

Incident 后续工作仍只能映射为 Requirement、Bug、Incident、Tech Debt 或 Maintenance，不新增 Monitoring Improvement、Architecture Improvement 等 Work Item Type。

当前没有 Emergency Release 快捷流程。在明确 Policy 获得批准并实现前，Incident 必须经过现有测试、CI、Review、环境 Gate 和 Production Approval。

---

## 13. Skill

Skill 是一个自包含的可复用执行能力。

Skill 位于：

`.agents/skills/`

Skill 可以包含：

- `SKILL.md`
- `scripts/`
- `templates/`
- `examples/`

需要执行脚本时，脚本必须放在对应 Skill 自身目录内。

本项目不创建顶层 `scripts/` 目录。

Skill 与其他概念边界：

- Workflow：什么时候做什么。
- Policy：允许什么、禁止什么、必须满足什么。
- Role：谁负责。
- Template：产物长什么样。
- Skill：某个具体动作如何完成。

如果能力依赖当前无法接入的真实外部系统：

- 不得伪造成功；
- 应定义清晰的 Skill 接口和使用说明；
- 可以提供 Mock / Stub / 示例；
- 明确标记真实接入仍未完成。

---

## 14. Documentation Maintenance

当用户表达“记录、沉淀、保存到文档、更新项目知识”等意图时，Agent 必须进入 Documentation Workflow：

`Classify Content → Find Existing Source of Truth → Prefer Updating Existing Document → Update → Check Related Documents → Consistency Review → Commit`

文档路由固定为：

- 系统事实 → `docs/system/`
- 总体架构 → `docs/architecture/`
- 详细设计 → `docs/design/`
- 讨论方案 → `docs/rfcs/`
- 重要技术决策 → `docs/adr/`
- 测试规范 → `docs/testing/`
- 运维操作 → `docs/runbooks/`
- Work Item → `work/<type>/<id>/`
- 单服务内部知识 → `repos/<service>/docs/`，实际修改必须在该服务 Issue Worktree 中完成

已有 Source of Truth 时必须优先更新，不得为了维护方便创建重复 Markdown。新信息与现有设计冲突时必须进入 `ASK_HUMAN`，不得静默覆盖。

执行入口是 `.agents/workflows/documentation.md`、`.agents/policies/documentation.md`、`.agents/roles/documenter.md` 和 `.agents/skills/documentation/`。

---

## 15. 文档与 ADR

系统长期知识统一位于 `docs/`。

其中：

- `docs/system/`：系统事实和服务全局视图。
- `docs/architecture/`：系统总体架构。
- `docs/design/`：模块或能力的详细设计。
- `docs/rfcs/`：尚处于讨论阶段的技术提案。
- `docs/adr/`：已经确定的重要跨服务 / Workspace 技术决策。
- `docs/testing/`：全局测试策略和规范。
- `docs/runbooks/`：运维、部署、回滚等操作手册。
- `docs/postmortems/`：跨 Incident 的长期工程知识、模式和索引；不得自动复制 Incident 的复盘正文。

Incident 的事故复盘正文唯一位于 `work/incidents/<id>/postmortem.md`。

只影响单个服务内部的 ADR，可以位于：

`repos/<service>/docs/adr/`

跨服务或 Workspace 级 ADR 必须放：

`docs/adr/`

ADR 不应通过直接改写旧 Decision 的方式覆盖历史。

架构决策发生变化时，应新增 ADR，并通过 Supersedes / Superseded By 表达演进关系。

---

## 16. 完成规则

不得因为“代码已经写完”就宣布 Work Item 完成。

Work Item 必须满足适用的：

- Acceptance Criteria；
- Implementation Plan；
- Definition of Done；
- 测试要求；
- CI；
- Review；
- 文档更新要求；
- 环境 Gate；
- 发布后验证。

只有所有适用条件满足后，才能将 Work Item 标记为 DONE。
