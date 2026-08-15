# Agent Engineering Workspace 架构设计

## 1. 文档定位

本文档是 Agent Engineering Workspace 的总体架构与设计基线。

它描述：

- Workspace 的目标和边界；
- 顶层目录结构；
- Multi-Repo 微服务组织方式；
- Agent 如何获得系统全局视角；
- Work Item 模型；
- Requirement / Bug / Incident / Tech Debt / Maintenance 的处理方式；
- Issue 与 Plan 的生成和组织方式；
- Workflow / Policy / Role / Template / Skill 模型；
- 需求分析、开发、测试、排错、Review、CI、环境推进和发布流程；
- 人与 Agent 的决策边界；
- Local / Daily / Staging / Production 四套环境的自动推进原则；
- ADR / RFC / Design / Architecture 的职责边界。

本文档是实现本框架时的架构基线。

任何实现不得为了方便而擅自改变本文档已经确定的核心模型。

---

# 2. 背景

现代业务系统通常由多个独立微服务组成。

一个业务需求可能同时涉及：

- member-service
- order-service
- payment-service
- points-service
- notification-service
- 其他业务服务

这些服务通常：

- 位于不同 Git Repository；
- 由不同语言或框架实现；
- 拥有独立 CI/CD；
- 拥有独立数据库或数据边界；
- 通过 API、Event、Message Queue 等方式通信；
- 需要跨服务联调；
- 需要经过 Local、Daily、Staging、Production 多套环境验证。

如果 Agent 只在某一个 Service Repo 中工作，它很难完整理解：

- 整个系统有哪些服务；
- 每个服务负责什么；
- 一个需求真正影响哪些服务；
- 跨服务调用链是什么；
- 哪些服务可以并行修改；
- 哪些 Contract 必须保持兼容；
- 多个服务应按照什么顺序开发和发布。

因此需要一个统一的 Multi-Repo Engineering Workspace。

Agent 始终从 Workspace 根目录工作，获得整个微服务系统的全局代码和知识视角，同时保持各微服务 Git Repository 的独立性。

---

# 3. 核心目标

本项目目标是建立一套面向 Codex / AI Agent 的统一研发 Workspace，使用户可以主要提供：

- Requirement；
- Bug 描述；
- Incident 描述；
- Tech Debt；
- Maintenance 任务；

然后由 Agent 尽可能自主完成：

1. 理解 Work Item；
2. 获取整个系统全局视角；
3. 分析所有可能受影响的微服务；
4. 读取真实代码验证影响范围；
5. 补充 Requirement Analysis；
6. 发现缺失信息；
7. 必要时向用户 Clarify；
8. 自动拆分服务级 Issue；
9. 自动生成跨服务总体 Plan；
10. 自动生成各 Issue Implementation Plan；
11. 必要时生成 RFC / ADR；
12. 建立 Issue 依赖关系；
13. 创建 Branch / Worktree；
14. 多 Agent 并行开发；
15. 编写代码；
16. 编写测试；
17. 自动运行测试；
18. 自动排查失败；
19. 自动修复；
20. Self Review；
21. 创建 PR；
22. 处理 CI Failure；
23. Reviewer Agent Review；
24. 修复 Review 问题；
25. 推进 Local；
26. 推进 Daily；
27. 推进 Staging；
28. 请求 Production Approval；
29. Production 部署；
30. Production Verification；
31. 完成 Work Item。

用户应主要处理：

- Agent 无法从现有信息推断的产品行为；
- 重大架构选择；
- 高影响决策；
- Production Approval；
- Agent 达到调试上限仍无法解决的问题。

---

# 4. 非目标

当前框架不要求额外实现一个复杂的独立 Agent 平台或新的 Web 管理系统。

实现形态固定为 Workspace 文件、Codex / Agent、Workflow、Policy、Role、Template、Skill 和必要的 Skill 内脚本；不新增常驻 Agent 服务、控制平面、独立数据库、调度平台或 Web UI。

当前设计重点是：

- Workspace；
- 规则；
- 知识；
- Work Item；
- Multi-Repo；
- Worktree；
- Skill；
- Agent Workflow。

Codex / Agent 从 Workspace 根目录运行并按照 `AGENTS.md` 和 `.agents/` 执行。

本文档不引入以下已明确排除的顶层结构：

- 顶层 `contracts/`
- 顶层 `scripts/`
- 顶层 `config/`
- 顶层 `releases/`
- 顶层 `system/`
- 顶层 `adr/`
- `.agents/contracts/`

其中：

- System Knowledge 统一位于 `docs/system/`；
- ADR 统一位于 `docs/adr/`；
- Issue / Plan / Release 归属于各自 Work Item；
- Skill 所需脚本放入 Skill 自身目录；
- Agent 产物模板位于 `.agents/templates/`；
- 完成标准和 Gate 位于 `.agents/policies/`。

首次实现上述 Workspace 机制属于 Bootstrap。Bootstrap 不要求先调用尚未实现的 Work Item、Issue、Plan 自动化或服务 Worktree，但只能修改 Workspace 自身内容，不得修改 `repos/<service>/` 业务代码，也不豁免测试、Review、真实性和 Architecture Conformance Review。机制可用后，普通研发工作恢复完整 Work Item 流程。

---

# 5. 顶层目录

最终顶层目录：

```text
workspace/
├── README.md
├── AGENTS.md
│
├── .agents/
│   ├── README.md
│   ├── workflows/
│   ├── policies/
│   ├── roles/
│   ├── templates/
│   └── skills/
│
├── docs/
│   ├── system/
│   ├── architecture/
│   ├── design/
│   ├── rfcs/
│   ├── adr/
│   ├── testing/
│   ├── runbooks/
│   └── postmortems/
│
├── work/
│   ├── requirements/
│   ├── bugs/
│   ├── incidents/
│   ├── tech-debt/
│   └── maintenance/
│
├── repos/
│   ├── service-a/
│   ├── service-b/
│   └── ...
│
└── worktrees/
```

五个核心区域：

| 目录 | 定位 |
|---|---|
| `.agents/` | Agent 怎么工作 |
| `docs/` | Agent 对系统知道什么 |
| `work/` | Agent 当前在做什么 |
| `repos/` | 系统真实代码是什么 |
| `worktrees/` | Agent 在哪里实际修改代码 |

根文件：

| 文件 | 定位 |
|---|---|
| `README.md` | 给人看的 Workspace 使用入口 |
| `AGENTS.md` | 给 Agent 看的执行入口 |

---

# 6. `.agents/` 模型

`.agents/` 用于固定 Agent 的研发协议。

```text
.agents/
├── README.md
│
├── workflows/
│   ├── intake.md
│   ├── requirement.md
│   ├── bug.md
│   ├── incident.md
│   ├── documentation.md
│   ├── planning.md
│   ├── development.md
│   ├── troubleshooting.md
│   ├── review.md
│   ├── promotion.md
│   └── release.md
│
├── policies/
│   ├── architecture.md
│   ├── decision-making.md
│   ├── service-boundary.md
│   ├── git.md
│   ├── coding.md
│   ├── testing.md
│   ├── debugging.md
│   ├── compatibility.md
│   ├── environments.md
│   ├── deployment.md
│   ├── rollback.md
│   ├── production-safety.md
│   ├── documentation.md
│   ├── definition-of-ready.md
│   ├── definition-of-done.md
│   └── environment-gates.md
│
├── roles/
│   ├── analyst.md
│   ├── architect.md
│   ├── planner.md
│   ├── developer.md
│   ├── debugger.md
│   ├── tester.md
│   ├── documenter.md
│   └── reviewer.md
│
├── templates/
│   ├── requirement.md
│   ├── bug.md
│   ├── incident.md
│   ├── tech-debt.md
│   ├── maintenance.md
│   ├── issue.md
│   ├── plan.md
│   ├── decision.md
│   ├── adr.md
│   ├── postmortem.md
│   └── release.md
│
└── skills/
    ├── scm/
    ├── development/
    ├── testing/
    ├── diagnostics/
    ├── architecture/
    ├── documentation/
    ├── infrastructure/
    └── delivery/
```

---

# 7. Workflow / Policy / Role / Template / Skill

五个概念职责必须严格区分。

## 7.1 Workflow

回答：

> 当前阶段应该按照什么顺序做什么。

例如：

```text
Requirement
→ Analysis
→ Issue Decomposition
→ Planning
→ Development
→ Testing
→ Review
→ Promotion
→ Release
```

Workflow 不负责实现具体命令。

---

## 7.2 Policy

回答：

> 什么必须做，什么禁止做，什么条件才允许进入下一步。

例如：

- 禁止直接修改 `main`；
- 禁止直接在 `repos/` 开发；
- 新功能必须有测试；
- Bug Fix 必须优先添加 Regression Test；
- CI 未通过禁止继续发布；
- Production 默认需要人工批准；
- 禁止通过 Skip Test 伪造成功；
- Definition of Ready；
- Definition of Done；
- Environment Gate。

---

## 7.3 Role

回答：

> 当前 Agent 以什么职责工作。

主要角色：

### Analyst

负责：

- 理解 Work Item；
- 分析业务目标；
- 识别 Scope；
- 提取 Acceptance Criteria；
- 发现不明确项；
- 初步识别影响服务。

### Architect

负责：

- 跨服务技术分析；
- 服务边界；
- API / Event Compatibility；
- Design / RFC / ADR；
- 重大技术方案 Review。

### Planner

负责：

- Issue Decomposition；
- Dependency Graph；
- Requirement Overview Plan；
- Service Plan；
- Test Plan；
- Rollout / Rollback 考虑。

### Developer

负责：

- Worktree 开发；
- Code；
- Tests；
- Local Verification；
- PR 修复。

### Debugger

负责：

- Failure Evidence；
- Reproduction；
- Hypothesis；
- Root Cause；
- Fix Verification。

### Tester

负责：

- Unit / Integration / Contract / E2E / Regression / Scenario Test；
- Environment Verification。

### Documenter

负责：

- 内容分类；
- 定位现有 Source of Truth；
- 优先维护已有文档；
- 检查关联文档；
- 一致性 Review；
- 发现新信息与已批准设计冲突时进入 `ASK_HUMAN`，不得静默覆盖。

### Reviewer

负责：

- 独立检查实现；
- Architecture Compliance；
- Plan Compliance；
- Correctness；
- Compatibility；
- Tests；
- Security / Performance / Regression Risk。

---

## 7.4 Template

回答：

> Agent 生成的研发产物应该长什么样。

例如：

- Requirement；
- Issue；
- Plan；
- Decision；
- ADR；
- Postmortem；
- Release。

Template 不负责流程推进。

---

## 7.5 Skill

回答：

> 某个具体动作如何执行。

Skill 是自包含能力包。

推荐结构：

```text
.agents/skills/scm/git-worktree/
├── SKILL.md
├── scripts/
├── templates/
└── examples/
```

其中只有 `SKILL.md` 是必要入口，其他目录按 Skill 实际需求创建。

Skill 所需脚本必须放 Skill 自身目录。

不创建顶层 `scripts/`。

---

# 8. `docs/` 工程知识库

`docs/` 是整个 Workspace 的 Engineering Knowledge Base。

```text
docs/
├── system/
├── architecture/
├── design/
├── rfcs/
├── adr/
├── testing/
├── runbooks/
└── postmortems/
```

Incident 的完整事故复盘正文位于 `work/incidents/<id>/postmortem.md`。`docs/postmortems/` 只保存跨 Incident 的长期工程知识、模式、索引和相关 Runbook 链接，不自动复制同一篇复盘正文。

---

# 9. `docs/system/`

`docs/system/` 描述系统事实，而不是详细代码实现。

```text
docs/system/
├── README.md
├── services.yaml
├── dependencies.yaml
├── environments.yaml
└── domains/
    ├── member.md
    ├── order.md
    ├── payment.md
    └── ...
```

## 9.1 `services.yaml`

是整个 Workspace 的服务注册表。

它应该让 Agent 快速知道：

- 系统有哪些服务；
- 服务代码在哪；
- Git Repository 在哪；
- 默认分支；
- 服务属于什么 Domain；
- 服务负责什么；
- 服务拥有什么数据 / 能力；
- 服务对外提供什么；
- 服务依赖什么。

示例：

```yaml
services:
  order-service:
    path: repos/order-service
    repository: git@github.com:company/order-service.git
    default_branch: main
    domain: order

    description: >
      负责订单创建、订单状态流转、
      订单查询以及订单生命周期管理。

    owns:
      - order
      - order-status

    provides:
      - Order API
      - OrderCreated event
      - OrderPaid event

    depends_on:
      - member-service
      - payment-service
```

这是 Agent 初步影响分析的重要入口。

---

## 9.2 `dependencies.yaml`

用于描述跨服务拓扑和依赖关系。

可以区分：

- Sync API；
- Async Event；
- Consumes；
- Provides。

示例：

```yaml
dependencies:
  order-service:
    sync:
      - member-service

    async:
      - payment-service

  points-service:
    consumes:
      - order.paid
```

真实影响范围仍需通过 `repos/` 代码确认。

---

## 9.3 `environments.yaml`

定义：

- local
- daily
- staging
- production

以及各环境基本用途和推进规则。

详细 Gate 由 `.agents/policies/environment-gates.md` 定义。

---

## 9.4 `domains/`

描述长期业务领域知识。

例如：

```text
docs/system/domains/member.md
docs/system/domains/order.md
docs/system/domains/payment.md
```

这里解释业务领域，而不是复制 Service README。

---

# 10. Architecture / Design / RFC / ADR

## Architecture

`docs/architecture/`

描述：

> 系统现在整体是什么样。

例如：

- 总体架构；
- 核心组件；
- 关键数据流；
- 部署拓扑；
- Agent Engineering Workspace 总体设计。

---

## Design

`docs/design/`

描述：

> 某个长期存在的系统或模块具体怎么设计。

Design 生命周期通常长于单个 Work Item。

---

## RFC

`docs/rfcs/`

表示：

> 尚在讨论的技术提案。

RFC 记录候选方案和讨论。

---

## ADR

`docs/adr/`

表示：

> 已经确定的重要技术决策以及当时为什么这么决定。

典型关系：

```text
Issue / Problem
      ↓
RFC（必要时）
      ↓
Decision
      ↓
ADR
      ↓
Implementation
```

跨服务 / Workspace ADR 位于：

`docs/adr/`

单服务内部 ADR 可以位于：

`repos/<service>/docs/adr/`

ADR 不覆盖历史。

方案发生变化时新增 ADR，并建立 Supersedes 关系。

---

# 11. Work Item 模型

所有进入研发体系的工作统一叫 Work Item。

```text
Work Item
├── Requirement
├── Bug
├── Incident
├── Tech Debt
└── Maintenance
```

---

# 12. Requirement

Requirement 是新业务需求或新能力。

典型目录：

```text
work/requirements/REQ-001-member-points/
├── requirement.md
├── analysis.md
├── decisions.md
├── status.yaml
│
├── issues/
│   ├── ISSUE-001-order-service.md
│   └── ISSUE-002-points-service.md
│
├── plans/
│   ├── overview.md
│   ├── ISSUE-001-order-service.md
│   └── ISSUE-002-points-service.md
│
└── release/
    ├── manifest.yaml
    ├── rollout.md
    └── verification.md
```

说明：

### `requirement.md`

保存原始需求及结构化需求信息。

### `analysis.md`

保存 Agent 的需求分析：

- Goal；
- Scope；
- Non-goals；
- Constraints；
- Acceptance Criteria；
- Candidate Services；
- Confirmed Affected Services；
- Dependency Graph；
- Risks；
- Open Questions。

### `decisions.md`

保存该 Work Item 过程中需要用户确认的产品或技术决策。

### `status.yaml`

保存 Work Item 当前阶段和子项状态。

### `issues/`

保存 Agent 拆出的服务级 Issue。

### `plans/overview.md`

保存跨服务总体实施方案：

- 整体技术流；
- 服务依赖；
- 开发依赖；
- Contract；
- 测试策略；
- 发布顺序。

### `plans/<issue-id>-<service>.md`

保存某个服务级 Issue 的详细 Implementation Plan。

### `release/`

保存这个 Work Item 最终作为整体发布时的信息。

不是所有 Work Item 都强制存在 Release 文件；只有真正涉及部署时才需要。

---

# 13. Bug

Bug 是已经存在的功能缺陷，但不一定是线上事故。

典型目录：

```text
work/bugs/BUG-023-order-duplicate/
├── bug.md
├── investigation.md
├── decisions.md
├── status.yaml
├── issues/
├── plans/
└── release/
```

Bug Workflow 重点：

```text
Bug
→ Evidence
→ Reproduce
→ Root Cause
→ Regression Test
→ Fix Plan
→ Code
→ Tests
→ PR
→ CI
→ Review
→ Environment Promotion
```

---

# 14. Incident

Incident 是生产环境线上故障或严重异常。

不能使用普通 Requirement Workflow 代替。

典型目录：

```text
work/incidents/INC-007-payment-failure/
├── incident.md
├── investigation.md
├── mitigation.md
├── decisions.md
├── status.yaml
├── issues/
├── plans/
├── release/
└── postmortem.md
```

其中 `postmortem.md` 是该 Incident 事故复盘正文的 Source of Truth。

Incident 的核心区别：

> 先恢复服务，再进行永久修复。

流程：

```text
DETECTED
↓
TRIAGING
↓
ASSESSING_IMPACT
↓
INVESTIGATING
↓
MITIGATING（必要时）
↓
STABLE
↓
ROOT_CAUSE
↓
FIX_PLANNING
↓
FIXING
↓
REGRESSION_TEST
↓
PR
↓
CI
↓
REVIEW
↓
RELEASE
↓
PRODUCTION_VERIFYING
↓
RESOLVED
↓
POSTMORTEM（严重事故）
```

Incident 后续事项仍只能按实际性质映射为 Requirement、Bug、Incident、Tech Debt 或 Maintenance，不新增 Monitoring Improvement、Architecture Improvement 等 Work Item Type。

---

# 15. Tech Debt

用于：

- 技术债；
- 重构；
- 长期工程质量问题；
- 现有实现逐步淘汰。

它仍然经过：

```text
Analysis
→ Issue
→ Plan
→ Development
→ Test
→ Review
→ Promotion
```

但 Acceptance Criteria 更偏工程指标而不是产品行为。

---

# 16. Maintenance

用于：

- 依赖升级；
- Runtime 升级；
- 工程配置维护；
- 非产品功能性质的系统维护。

不得因为是 Maintenance 就绕过：

- Tests；
- CI；
- Review；
- Compatibility；
- Environment Gate。

---

# 17. Requirement 自动分析流程

用户提供 Requirement 后，Agent 不应立即 Coding。

流程：

```text
Requirement
     ↓
Read docs/system
     ↓
Understand Domains
     ↓
Read Architecture / ADR
     ↓
Candidate Services
     ↓
Inspect repos/*
     ↓
Confirmed Affected Services
     ↓
Clarification / Decision
     ↓
Issue Decomposition
     ↓
Planning
     ↓
Definition of Ready
     ↓
Development
```

---

# 18. Clarification 与 Decision

两个状态必须区分。

## NEEDS_CLARIFICATION

表示：

> Agent 还不知道用户到底想要什么。

例如：

- 取消任务后是否允许恢复？
- 积分失败是否展示给用户？
- 某个业务状态的定义缺失。

---

## NEEDS_DECISION

表示：

> Requirement 已经理解，但存在需要用户拥有决策权的重要选择。

例如：

- 是否允许 Breaking Change；
- 是否引入新基础设施；
- 两个架构方案都有明显长期影响。

---

# 19. Human Decision 格式

Agent 询问用户时必须尽量降低用户认知负担。

标准格式：

```text
Decision Required

问题：
...

Context：
...

Option A：
...

Pros：
...

Cons：
...

Option B：
...

Pros：
...

Cons：
...

Recommendation：
...

Reason：
...

Impact：
...
```

用户应该可以通过：

```text
A
```

或者：

```text
按推荐方案
```

继续推进。

---

# 20. Issue 模型

Requirement 跨多个微服务时，一个 Requirement 应拆成多个服务级 Issue。

同一 Work Item 可以针对同一个 Service 拆出多个独立 Issue。每个 Issue 一一对应自己的 Plan、Branch、Worktree 和 PR。

例如：

```text
REQ-001
会员购买成功后发放积分

├── ISSUE-001 order-service
├── ISSUE-002 points-service
└── ISSUE-003 notification-service
```

每个 Issue 必须尽量：

- Small；
- Independent；
- Testable；
- Reviewable。

Issue 应至少包含：

- ID；
- Title；
- Parent Work Item；
- Affected Service；
- Goal；
- Scope；
- Non-goals；
- Acceptance Criteria；
- Dependencies；
- Status。

如果使用 GitHub / GitLab Issue，可将本地 Issue Spec 同步到外部 Issue Tracker。

本地 Work Item 仍保存需求上下文和规格；实际外部 Issue 状态可以由对应平台作为执行状态来源。

---

# 21. Plan 模型

Plan 回答：

> 这个 Issue 准备怎么实现，以及怎么证明它实现正确。

Plan 至少包含：

- Issue；
- Context；
- Scope；
- Non-goals；
- Existing Architecture；
- Technical Approach；
- Affected Modules；
- API / Event / DB Change；
- Implementation Steps；
- Error Handling；
- Test Plan；
- Migration；
- Rollback；
- Risks；
- Related ADR；
- Definition of Done。

测试方案是 Plan 的组成部分。

没有 Test Plan 的复杂 Implementation Plan 不完整。

---

# 22. Multi-Repo Workspace

所有微服务：

```text
repos/
├── member-service/
├── order-service/
├── payment-service/
├── points-service/
└── ...
```

每个目录仍然拥有自己的 `.git/`。

这不是 Monorepo。

Workspace 不使用 Git Submodule 管理 `repos/` 或 `worktrees/`。`repos/<service>/` 是独立 Clone；外层 Workspace Git 不跟踪其中代码，也不把服务仓库登记为 gitlink。

模型是：

```text
逻辑：
Multi Repo

物理工作空间：
Unified Workspace
```

Agent 从 Workspace 根目录执行，因此可以同时读取多个服务。

---

# 23. `repos/` 与 `worktrees/`

## repos

定位：

> 系统真实代码和基准视图。

Agent 使用它：

- 搜索代码；
- 理解现有实现；
- 验证系统文档；
- 做影响分析；
- 查看服务内部 AGENTS / README / ADR / Design；
- 确定当前默认分支状态。

默认不直接在这里进行 Work Item 开发。

---

## worktrees

定位：

> Agent 实际施工现场。

结构：

```text
worktrees/
└── REQ-001/
    ├── ISSUE-001-order-service/
    ├── ISSUE-002-order-service/
    └── ISSUE-003-points-service/
```

例如：

```text
repos/order-service
    ↓
基准 main

worktrees/REQ-001/ISSUE-001-order-service
    ↓
feature/REQ-001-ISSUE-001-order-service
```

最小开发隔离单元是 Issue：

```text
Issue
↓
Plan
↓
Branch
↓
Worktree
↓
PR
```

同一 Work Item 可以针对同一 Service 拆出多个 Issue。每个 Issue 必须拥有独立 Plan、Branch、Worktree 和 PR；并行 Issue 不得共享可写 Worktree。

---

# 24. Git 开发规范

核心规则：

1. `main` / 默认分支保持稳定。
2. 禁止直接在默认分支开发。
3. 一个服务级 Issue 使用独立 Branch。
4. 并行 Agent 使用独立 Worktree。
5. Commit 使用 Conventional Commits。
6. 一个 Commit 尽量对应一个逻辑修改。
7. PR 必须关联 Work Item / Issue。
8. CI 未通过不得 Merge。
9. 禁止对共享默认分支 Force Push。
10. 公共历史出问题优先 Revert，而不是改写历史。

Branch 示例：

```text
feature/REQ-001-ISSUE-001-order-service
fix/BUG-023-ISSUE-001-order-service
hotfix/INC-007-ISSUE-001-payment-service
refactor/TECH-015-ISSUE-001-cache-service
chore/MAINT-003-ISSUE-001-order-service
```

---

# 25. Testing 模型

测试贯穿整个开发生命周期。

不是：

```text
Code
→ 最后补测试
```

而是：

```text
Issue
  └── Acceptance Criteria
       ↓
Plan
  └── Test Plan
       ↓
Code + Tests
       ↓
PR
  └── Test Result
       ↓
CI
```

---

# 26. 测试层级

根据变更范围使用：

### Unit Test

验证小范围代码逻辑。

### Service Integration Test

验证单服务内部组件之间协作。

### Contract Test

验证服务之间 API/Event Schema 和消费者兼容性。

### Cross-Service Integration Test

验证多个微服务组合。

### E2E Test

从用户 / 业务入口跑完整链路。

### Regression Test

Bug / Incident 修复时证明问题不会重新出现。

### Scenario Test

验证 Requirement 的业务 Acceptance Criteria。

---

# 27. Troubleshooting Workflow

任何失败统一进入：

```text
DETECTED
↓
COLLECTING_EVIDENCE
↓
REPRODUCING
↓
CLASSIFYING
↓
FORMING_HYPOTHESIS
↓
VALIDATING_HYPOTHESIS
↓
ROOT_CAUSE_FOUND
↓
CREATING_REGRESSION_TEST（适用时）
↓
FIXING
↓
VERIFYING
↓
REGRESSION_TESTING
↓
RESOLVED
```

---

# 28. 问题分类

Agent 至少应考虑：

- BUILD
- TEST
- CODE
- DEPENDENCY
- CONFIG
- ENVIRONMENT
- DATABASE
- NETWORK
- CONCURRENCY
- CI
- FLAKY
- UNKNOWN

不同类型采用不同排查路径。

---

# 29. Debug 原则

失败后第一步不是改代码。

标准动作：

1. Capture failing command；
2. Capture relevant error；
3. 找第一处 actionable error；
4. 判断是否可复现；
5. 缩小失败范围；
6. 检查环境与依赖；
7. 检查相关最近改动；
8. 建立 Hypothesis；
9. 最小验证；
10. 找 Root Cause；
11. 添加 Regression Test；
12. Fix；
13. Layered Verification。

禁止：

```text
同时改多个无关位置
→ 测试碰巧通过
→ 不知道为什么
```

---

# 30. 调试预算

为了避免无限循环，同一根因问题应限制有效修复尝试次数。

默认可以采用：

```text
3 次主要有效 Hypothesis / Fix Attempt
```

超过预算后进入：

`NEEDS_DECISION`

此时必须向用户提供：

- Problem；
- Reproduction；
- Evidence；
- 已排除内容；
- Attempts；
- 当前最可能 Root Cause；
- Recommendation。

不能只输出：

> 我解决不了。

---

# 31. Review Workflow

开发者完成：

```text
Implementation
↓
Tests
↓
Self Review
↓
PR
↓
Reviewer Agent
```

Reviewer Agent 尽量不参与原始实现。

Reviewer 检查：

- Correctness；
- Architecture；
- Plan；
- Requirement；
- API / Event Compatibility；
- Error Handling；
- Concurrency；
- Security；
- Performance；
- Tests；
- Backward Compatibility；
- Scope Creep。

如果：

```text
Changes Requested
```

则：

```text
Reviewer
↓
Developer Fix
↓
Tests
↓
CI
↓
Re-review
```

直到无 Blocking Finding。

PR 必须在 CI 和 Review 均通过后 Merge。后续构建使用实际进入目标默认分支的最终 Source Commit，而不是 PR Head 的临时 Commit。

Local 和 PR CI 阶段出现的 Build 是验证构建，不产生可向环境推进的权威 Artifact。

---

# 32. CI Loop

PR 创建以后：

```text
CI
├── Lint
├── Build
├── Unit
├── Integration
├── Contract
└── 其他适用检查
```

CI 失败：

```text
CI FAIL
↓
Read Failure
↓
Collect Evidence
↓
Troubleshooting
↓
Fix
↓
Local Verification
↓
Push
↓
CI Again
```

CI 红色时不得继续环境 Promotion。

---

# 33. 环境模型

固定环境：

```text
LOCAL
↓
DAILY
↓
STAGING
↓
PRODUCTION
```

Agent 可以自动推进，但必须满足每个环境的 Gate。

---

# 34. Local

主要用途：

- Development；
- Build；
- Lint；
- Unit Test；
- Service Integration Test；
- Local Scenario；
- 基础验证。

达到 `LOCAL_READY` 后才进入 Daily。

典型 Gate：

- Build PASS；
- Lint PASS；
- Unit PASS；
- Integration PASS；
- 相关服务可启动；
- Migration 验证通过（如适用）。

---

# 35. Daily

用于日常集成环境。

主要验证：

- 多服务联合部署；
- Health；
- Contract；
- Integration；
- Requirement Scenario；
- 基础跨服务链路。

如果 Work Item 涉及多个服务，不能仅因为一个服务部署成功就标记 DAILY_READY。

必须等待所有相关服务和必要的跨服务验证完成。

---

# 36. Staging

预发环境应尽量接近 Production。

主要验证：

- Deploy；
- Health；
- Smoke；
- E2E；
- Regression；
- Compatibility；
- DB Migration；
- Rollback Plan；
- 必要的监控检查。

只有达到 `STAGING_READY` 后才能请求 Production Approval。

---

# 37. Production

默认：

```text
STAGING_READY
↓
PRODUCTION_APPROVAL_REQUIRED
↓
Human Approve
↓
PRODUCTION_DEPLOYING
```

原则：

> Production 部署执行可以自动，但 Production 授权默认人工。

Production 部署后必须继续：

```text
Deploy
↓
Health
↓
Smoke
↓
Metrics / Error
↓
Business Verification
↓
Stable
↓
DONE
```

如果生产验证失败，按照 Deployment / Rollback / Incident 相关 Workflow 处理。

---

# 38. Build Once, Promote Same Artifact

一个服务版本应：

```text
PR
↓
CI
↓
Review
↓
Merge
↓
目标默认分支最终 Source Commit
↓
Build Once
↓
Artifact
↓
Daily
↓
Staging
↓
Production
```

不得：

```text
Daily build A
Staging build B
Production build C
```

然后认为它们是同一版本。

环境推进的是同一个已经验证过的 Artifact。

Release Manifest 必须记录目标默认分支、最终 Source Commit、Artifact ID 和 Digest。任何新 Commit 都产生新 Artifact，旧 Artifact 的环境验证不得自动继承。

---

# 39. 多服务发布顺序

跨服务需求需要考虑：

- Consumer First；
- Producer Second；
- Backward Compatibility；
- DB Migration；
- Event Version；
- API Version；
- Rollback Order。

开发依赖和发布依赖不是同一概念。

Contract 确定后，多个服务可以并行开发，即使其中一个服务最终需要先部署。

---

# 40. Release 信息

Release 不作为顶层目录。

归属于 Work Item：

```text
work/<type>/<id>/release/
```

典型：

```text
release/
├── manifest.yaml
├── rollout.md
└── verification.md
```

## manifest.yaml

记录：

- Work Item；
- 涉及服务；
- 每个服务 Commit / Artifact；
- 目标默认分支、Merge 后最终 Source Commit 和 Artifact Digest；
- 发布顺序；
- 当前环境状态。

## rollout.md

记录：

- 部署顺序；
- Compatibility；
- Migration；
- Rollback；
- 环境推进。

## verification.md

记录：

- Daily 验证；
- Staging 验证；
- Production 验证；
- 最终结果。

不涉及部署的 Work Item 可以没有 `release/` 内容。

---

# 41. Incident 与环境流程

当前没有 Emergency Release 快捷流程。在明确的 Emergency Policy 获得批准并实现前，Incident 必须经过现有 Testing、CI、Review、Environment Gate 和 Production Approval，不得因为“这是线上问题”自行绕过测试和审批。

---

# 42. Service Boundary

Agent 分析或修改微服务时，应尊重已有服务边界。

默认禁止为了快速实现而：

- 跨服务直接修改其他服务数据库；
- 建立不合理共享数据库耦合；
- 绕过现有 API/Event 边界；
- 将属于一个领域的数据所有权随意转移。

如果现有架构确实如此，以真实代码和已有 ADR 为准。

如果需要改变服务边界，应进入重大架构决策流程。

---

# 43. Skill 体系

Skill 分类建议：

```text
.agents/skills/
├── scm/
├── development/
├── testing/
├── diagnostics/
├── architecture/
├── documentation/
├── infrastructure/
└── delivery/
```

---

# 44. SCM Skills

例如：

```text
scm/
├── repo-sync/
├── git-worktree/
├── git-commit/
├── git-rebase/
└── pull-request/
```

能力可能包括：

- Clone / Fetch Repo；
- 查看 Repo 状态；
- 创建 Branch；
- 创建 Worktree；
- 清理 Worktree；
- Commit；
- Rebase；
- Push；
- PR。

---

# 45. Development Skills

例如：

```text
development/
├── build/
├── lint/
└── service-run/
```

不同微服务可以有自己的 Service-specific Skill。

---

# 46. Testing Skills

例如：

```text
testing/
├── unit-test/
├── integration-test/
├── contract-test/
├── e2e-test/
├── regression-test/
└── scenario-test/
```

Skill 应支持返回结构化结果，便于 Workflow 判断是否通过 Gate。

---

# 47. Diagnostics Skills

例如：

```text
diagnostics/
├── log-analysis/
├── stacktrace-analysis/
├── metrics/
├── tracing/
├── database-query/
├── git-diff-analysis/
└── reproduce-bug/
```

如果日志、Metrics、Trace、DB 等真实平台尚未接入：

- 不伪造结果；
- 定义接口；
- 提供接入说明；
- 明确当前不可真实执行。

---

# 48. Architecture Skills

例如：

```text
architecture/
├── impact-analysis/
├── dependency-analysis/
├── api-analysis/
└── compatibility-analysis/
```

用于：

- 从 Requirement 推导候选服务；
- 分析 Service Dependency；
- 检查 API/Event Contract；
- 检查跨服务兼容性。

---

# 49. Infrastructure Skills

例如：

```text
infrastructure/
├── database/
├── docker/
└── kubernetes/
```

仅在项目真实需要且能够接入时实现。

Skill 不保存真实 Secret。

---

# 50. Delivery Skills

例如：

```text
delivery/
├── deploy/
├── verify/
├── rollback/
└── production-check/
```

用于环境 Promotion 和 Release。

---

# 51. Service-specific Skill

全局 Skill 位于：

`.agents/skills/`

如果某个微服务有特殊能力，例如支付回调模拟，可以在服务 Repo 内提供：

```text
repos/payment-service/
└── .agents/
    └── skills/
        ├── payment-sandbox/
        └── callback-replay/
```

全局 Skill 描述通用能力。

Service Skill 描述服务特殊能力。

不要维护重复实现的同名 Skill 覆盖关系。

---

# 51.1 Documentation Maintenance

当用户表达“记录、沉淀、保存到文档、更新项目知识”等意图时，Agent 自行执行：

```text
Classify Content
↓
Find Existing Source of Truth
↓
Prefer Updating Existing Document
↓
Update
↓
Check Related Documents
↓
Consistency Review
↓
Commit
```

Documentation Policy 固定路由：

| 内容 | Source of Truth |
|---|---|
| 系统事实 | `docs/system/` |
| 总体架构 | `docs/architecture/` |
| 详细设计 | `docs/design/` |
| 讨论方案 | `docs/rfcs/` |
| 重要技术决策 | `docs/adr/` |
| 测试规范 | `docs/testing/` |
| 运维操作 | `docs/runbooks/` |
| Work Item | `work/<type>/<id>/` |
| 单服务内部知识 | `repos/<service>/docs/`，实际修改在对应 Issue Worktree 中完成 |

已有 Source of Truth 时必须优先更新，不得为了维护方便创建重复 Markdown。新信息与现有设计冲突时进入 `ASK_HUMAN`，不得静默覆盖。

Documentation Skills 位于：

```text
.agents/skills/documentation/
├── find-document/
├── maintain-docs/
└── consistency-check/
```

协议入口还包括：

```text
.agents/workflows/documentation.md
.agents/policies/documentation.md
.agents/roles/documenter.md
```

---

# 52. Agent 执行顺序

处理一个 Work Item 时，默认上下文获取顺序：

```text
1. AGENTS.md
2. 本架构文档
3. 对应 Workflow
4. 适用 Policy
5. Work Item
6. docs/system/
7. Architecture / Design / ADR
8. repos/
9. Issue / Plan
10. 需要的 Skill
11. worktrees/
```

目的：

> 先知道规则和系统，再理解任务，再检查代码，最后实施。

---

# 53. Requirement 端到端状态机

推荐状态：

```text
DRAFT
↓
ANALYZING
↓
NEEDS_CLARIFICATION（如需要）
↓
CLARIFIED
↓
DECOMPOSING
↓
PLANNING
↓
PLAN_REVIEW
↓
NEEDS_DECISION（如需要）
↓
READY
↓
IMPLEMENTING
↓
VERIFYING
↓
DAILY
↓
STAGING
↓
PRODUCTION_APPROVAL
↓
PRODUCTION
↓
DONE
```

实际实现可以拆得更细，但语义必须保持。

---

# 54. Development Loop

```text
Issue
↓
Plan
↓
Branch
↓
Worktree
↓
Implementation
↓
Tests
├── PASS
│    ↓
│ Self Review
│
└── FAIL
     ↓
 Troubleshooting
     ↓
 Fix
     ↓
 Tests Again
```

---

# 55. CI Loop

```text
PR
↓
CI
├── PASS
│    ↓
│ Review
│
└── FAIL
     ↓
 Diagnose
     ↓
 Fix
     ↓
 Push
     ↓
 CI Again
```

---

# 56. Review Loop

```text
Reviewer
├── PASS
│    ↓
│ Ready
│
└── Changes Requested
     ↓
 Developer
     ↓
 Fix
     ↓
 Tests
     ↓
 CI
     ↓
 Reviewer Again
```

---

# 57. Environment Promotion Loop

```text
LOCAL
↓ Gate
DAILY
↓ Gate
STAGING
↓ Gate
PRODUCTION_APPROVAL
↓
PRODUCTION
↓ Verification
DONE
```

任一环境失败：

```text
Environment Verification FAIL
↓
Troubleshooting
↓
Fix
↓
Tests / CI
↓
重新部署当前环境
↓
重新验证
```

不是无条件从最开始重跑全部流程。

---

# 58. Definition of Ready

Work Item / Issue 进入实现前，至少应满足适用条件：

- Goal 明确；
- Scope 明确；
- Acceptance Criteria 明确；
- 影响服务已确认；
- Plan 已生成；
- Test Plan 已生成；
- 关键依赖已识别；
- Blocker 已处理；
- 必要的重大决策已完成。

不满足时不得假装 READY。

---

# 59. Definition of Done

Work Item 只有在适用条件全部满足时才算完成：

- Acceptance Criteria 满足；
- Plan 完成；
- 代码实现完成；
- Unit Test 通过；
- Integration Test 通过；
- 适用 Contract / E2E / Regression / Scenario Test 通过；
- CI 通过；
- Self Review 完成；
- Reviewer Agent Blocking Finding 已解决；
- 必要文档更新；
- 必要 ADR 更新；
- 环境 Gate 通过；
- Production Work Item 已完成发布后验证。

---

# 60. Source of Truth 原则

不同信息有不同事实来源。

### 架构规则

`docs/architecture/` + `docs/adr/`

### 系统全局知识

`docs/system/`

### Agent 执行规则

`.agents/`

### Work Item 上下文

`work/`

### 服务真实实现

`repos/<service>/`

### 当前实际开发修改

`worktrees/<work-item>/<issue>-<service>/`

任何系统文档与真实代码冲突时：

- 不能静默猜测；
- 先确认真实代码；
- 判断文档是否过期；
- 必要时更新文档；
- 如果涉及架构变化则按 ADR / Decision 流程处理。

---

# 61. 外部系统接入原则

可能涉及：

- GitHub / GitLab；
- CI；
- Kubernetes；
- Log Platform；
- Metrics；
- Tracing；
- Database；
- Release Platform。

框架必须允许通过 Skill 接入这些系统。

如果当前环境没有凭证或连接：

1. 不得声称已经完成真实操作；
2. 不得伪造 CI / Deploy / Log 查询结果；
3. 应保留清晰 Skill 接口；
4. 可以提供 Mock / 示例；
5. 明确说明真实接入仍待完成。

---

# 62. 根目录不应该继续膨胀

除非出现无法合理归属的新核心概念，否则不应继续向 Workspace 顶层增加目录。

当前顶层模型应保持：

```text
.agents/
docs/
work/
repos/
worktrees/
```

这五类足以表达当前设计。

---

# 63. Agent 的核心工作理念

这套框架不是让 Agent：

> 接到 Prompt 后直接开始写代码。

而是让 Agent按照工程状态机工作：

```text
Understand
↓
Analyze
↓
Plan
↓
Decide
↓
Implement
↓
Test
↓
Debug
↓
Review
↓
Integrate
↓
Promote
↓
Verify
```

用户负责提供目标和关键决策。

Agent 负责尽可能多的工程执行。

---

# 64. 最终端到端模型

```text
                     Work Item
                        │
                        ↓
                    Intake
                        │
                        ↓
                 System Analysis
                        │
                        ↓
                  Impact Analysis
                        │
                        ↓
            Clarification / Decision
                        │
                        ↓
                 Issue Decomposition
                        │
                        ↓
                     Planning
                        │
                        ↓
               Definition of Ready
                        │
                        ↓
          ┌──────── Service Issues ────────┐
          │               │                │
          ↓               ↓                ↓
    Issue Worktree   Issue Worktree   Issue Worktree
          │               │                │
      Developer        Developer        Developer
          │               │                │
    Code + Test +    Code + Test +    Code + Test +
   Local Verify     Local Verify     Local Verify
          │               │                │
          └───────────────┬────────────────┘
                          ↓
                       PR / CI
                          ↓
                        Review
                          ↓
                         Merge
                          ↓
             Default Branch Final Source Commit
                          ↓
                      Build Once
                          ↓
                 Immutable Artifact
                          ↓
                        Daily
                          ↓
                       Staging
                          ↓
                Production Approval
                          ↓
                     Production
                          ↓
                    Verification
                          ↓
                         DONE
```

---

# 65. 实现一致性要求

Codex 或其他 Agent 实现本框架时，必须在完成前进行 Architecture Conformance Review。

至少逐项检查：

- 顶层目录是否符合本文档；
- 是否错误新增已排除目录；
- `.agents/` 是否严格采用 Workflow / Policy / Role / Template / Skill；
- 是否包含 Documentation Workflow / Policy / Documenter Role 和文档一致性检查；
- System Knowledge 是否位于 `docs/system/`；
- ADR 是否位于 `docs/adr/`；
- Issue / Plan / Release 是否位于对应 Work Item；
- `repos/` 是否保持 Multi-Repo；
- `repos/` 和 `worktrees/` 是否未使用 Git Submodule；
- 是否禁止直接在 `repos/` 做 Work Item 开发；
- `worktrees/` 是否作为施工区；
- 同一 Work Item / Service 的多个 Issue 是否拥有独立 Plan、Branch、Worktree 和 PR；
- Requirement / Bug / Incident 是否具有不同 Workflow；
- 是否包含自动 Issue / Plan 生成逻辑；
- 是否仍然只有 Requirement / Bug / Incident / Tech Debt / Maintenance 五类 Work Item；
- 是否实现 Human Clarification / Decision 边界；
- 是否包含 Test / Troubleshooting / CI / Review Loop；
- 是否支持 Local / Daily / Staging / Production；
- Production 是否默认人工批准；
- Incident 是否不存在未批准的 Emergency 快捷 Gate；
- Incident Postmortem 正文是否未在 `docs/postmortems/` 重复维护；
- Artifact 是否由 Merge 后进入目标默认分支的最终 Source Commit 构建一次并按同一 Digest 推进；
- Bootstrap 是否仅用于首次 Workspace 机制建设；
- Documentation Maintenance 是否先查找并优先更新现有 Source of Truth，冲突时进入 `ASK_HUMAN`；
- Skill 内部是否可以自带 scripts；
- 是否避免伪造尚未接入的外部系统能力。

存在无法解释的偏差时，不得宣称实现完成。
