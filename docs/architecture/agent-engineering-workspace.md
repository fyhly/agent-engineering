# 智能体工程工作区架构设计

## 1. 文档定位

本文档是智能体工程工作区的总体架构与设计基线。

它描述：

- 工作区的目标和边界；
- 顶层目录结构；
- 多仓库微服务组织方式；
- Agent 如何获得系统全局视角；
- Work Item 模型；
- 需求、缺陷、事故、技术债和维护的处理方式；
- Issue 与 Plan 的生成和组织方式；
- 工作流、策略、角色、模板和技能模型；
- 需求分析、开发、测试、排错、评审、CI、环境推进和发布流程；
- 人与 Agent 的决策边界；
- 本地、日常、预发、生产四套环境的自动推进原则；
- 架构决策记录、技术提案、详细设计和总体架构的职责边界。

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

- 位于不同 Git 仓库；
- 由不同语言或框架实现；
- 拥有独立 CI/CD；
- 拥有独立数据库或数据边界；
- 通过接口、事件、消息队列等方式通信；
- 需要跨服务联调；
- 需要经过本地、日常、预发、生产多套环境验证。

如果智能体只在某一个服务仓库中工作，它很难完整理解：

- 整个系统有哪些服务；
- 每个服务负责什么；
- 一个需求真正影响哪些服务；
- 跨服务调用链是什么；
- 哪些服务可以并行修改；
- 哪些契约必须保持兼容；
- 多个服务应按照什么顺序开发和发布。

因此需要一个统一的多仓库工程工作区。

智能体始终从工作区根目录工作，获得整个微服务系统的全局代码和知识视角，同时保持各微服务 Git 仓库的独立性。

---

# 3. 核心目标

本项目目标是建立一套面向 Codex / AI 智能体的统一研发工作区，使用户可以主要提供：

- 需求（Requirement）；
- 缺陷（Bug）描述；
- 事故（Incident）描述；
- 技术债（Tech Debt）；
- 维护（Maintenance）任务；

然后由 Agent 尽可能自主完成：

1. 理解 Work Item；
2. 获取整个系统全局视角；
3. 分析所有可能受影响的微服务；
4. 读取真实代码验证影响范围；
5. 补充需求分析；
6. 发现缺失信息；
7. 必要时向用户澄清；
8. 自动拆分服务级 Issue；
9. 自动生成跨服务总体 Plan；
10. 自动生成各实施项的实施计划；
11. 必要时生成 RFC / ADR；
12. 建立 Issue 依赖关系；
13. 创建 Branch / Worktree；
14. 多 Agent 并行开发；
15. 编写代码；
16. 编写测试；
17. 自动运行测试；
18. 自动排查失败；
19. 自动修复；
20. 自我评审；
21. 创建 PR；
22. 处理 CI 失败；
23. 评审智能体评审；
24. 修复评审问题；
25. 推进 Local；
26. 推进 Daily；
27. 推进 Staging；
28. 请求生产批准；
29. 生产部署；
30. 生产验证；
31. 完成 Work Item。

用户应主要处理：

- Agent 无法从现有信息推断的产品行为；
- 重大架构选择；
- 高影响决策；
- 生产批准；
- Agent 达到调试上限仍无法解决的问题。

---

# 4. 非目标

当前框架不要求额外实现一个复杂的独立智能体平台或新的网页管理系统。

实现形态固定为工作区文件、Codex / 智能体、工作流、策略、角色、模板、技能和必要的技能内脚本；不新增常驻智能体服务、控制平面、独立数据库、调度平台或网页界面。

当前设计重点是：

- 工作区；
- 规则；
- 知识；
- Work Item；
- 多仓库；
- Worktree；
- 技能；
- 智能体工作流。

Codex / 智能体从工作区根目录运行并按照 `AGENTS.md` 和 `.agents/` 执行。

本文档不引入以下已明确排除的顶层结构：

- 顶层 `contracts/`
- 顶层 `scripts/`
- 顶层 `config/`
- 顶层 `releases/`
- 顶层 `system/`
- 顶层 `adr/`
- `.agents/contracts/`

其中：

- 系统知识统一位于 `docs/system/`；
- ADR 统一位于 `docs/adr/`；
- 实施项、计划和发布信息归属于各自工作项；
- 技能所需脚本放入技能自身目录；
- 智能体产物模板位于 `.agents/templates/`；
- 完成标准和门禁位于 `.agents/policies/`。

首次实现上述工作区机制属于初始化。初始化不要求先调用尚未实现的工作项、实施项、计划自动化或服务工作树，但只能修改工作区自身内容，不得修改 `repos/<service>/` 业务代码，也不豁免测试、评审、真实性和架构一致性评审。机制可用后，普通研发工作恢复完整工作项流程。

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
| `.agents/` | 智能体怎么工作 |
| `docs/` | 智能体对系统知道什么 |
| `work/` | 智能体当前在做什么 |
| `repos/` | 系统真实代码是什么 |
| `worktrees/` | 智能体在哪里实际修改代码 |

根文件：

| 文件 | 定位 |
|---|---|
| `README.md` | 给人看的工作区使用入口 |
| `AGENTS.md` | 给智能体看的执行入口 |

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

# 7. 工作流、策略、角色、模板与技能

五个概念职责必须严格区分。

## 7.1 工作流

回答：

> 当前阶段应该按照什么顺序做什么。

例如：

```text
需求（Requirement）
→ 分析
→ 实施项拆分
→ 规划
→ 开发
→ 测试
→ 评审
→ 环境推进
→ 发布
```

工作流不负责实现具体命令。

---

## 7.2 策略

回答：

> 什么必须做，什么禁止做，什么条件才允许进入下一步。

例如：

- 禁止直接修改 `main`；
- 禁止直接在 `repos/` 开发；
- 新功能必须有测试；
- 缺陷修复必须优先添加回归测试；
- CI 未通过禁止继续发布；
- 生产环境默认需要人工批准；
- 禁止通过跳过测试伪造成功；
- 就绪定义；
- 完成定义；
- 环境门禁。

---

## 7.3 角色

回答：

> 当前 Agent 以什么职责工作。

主要角色：

### 分析者

负责：

- 理解 Work Item；
- 分析业务目标；
- 识别范围；
- 提取验收标准；
- 发现不明确项；
- 初步识别影响服务。

### 架构师

负责：

- 跨服务技术分析；
- 服务边界；
- 接口或事件兼容性；
- 详细设计、技术提案和架构决策记录；
- 重大技术方案评审。

### 规划者

负责：

- 实施项拆分；
- 依赖图；
- 需求总体计划；
- 服务计划；
- 测试计划；
- 发布与回滚考虑。

### 开发者

负责：

- 工作树开发；
- 代码；
- 测试；
- 本地验证；
- PR 修复。

### 排错者

负责：

- 失败证据；
- 复现；
- 假设；
- 根因；
- 修复验证。

### 测试者

负责：

- 单元、集成、契约、端到端、回归和场景测试；
- 环境验证。

### 文档维护者

负责：

- 内容分类；
- 定位现有唯一事实源；
- 优先维护已有文档；
- 检查关联文档；
- 一致性评审；
- 发现新信息与已批准设计冲突时进入 `ASK_HUMAN`，不得静默覆盖。

### 评审者

负责：

- 独立检查实现；
- 架构一致性；
- 计划符合度；
- 正确性；
- 兼容性；
- 测试；
- 安全、性能和回归风险。

---

## 7.4 模板

回答：

> Agent 生成的研发产物应该长什么样。

例如：

- 需求（Requirement）；
- 实施项（Issue）；
- 计划（Plan）；
- 决策（Decision）；
- ADR；
- 事故复盘（Postmortem）；
- 发布信息（Release）。

模板不负责流程推进。

---

## 7.5 技能

回答：

> 某个具体动作如何执行。

技能是自包含能力包。

推荐结构：

```text
.agents/skills/scm/git-worktree/
├── SKILL.md
├── scripts/
├── templates/
└── examples/
```

其中只有 `SKILL.md` 是必要入口，其他目录按技能实际需求创建。

技能所需脚本必须放在技能自身目录。

不创建顶层 `scripts/`。

---

# 8. `docs/` 工程知识库

`docs/` 是整个工作区的工程知识库。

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

事故的完整复盘正文位于 `work/incidents/<id>/postmortem.md`。`docs/postmortems/` 只保存跨事故的长期工程知识、模式、索引和相关运维手册链接，不自动复制同一篇复盘正文。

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

是整个工作区的服务注册表。

它应该让 Agent 快速知道：

- 系统有哪些服务；
- 服务代码在哪；
- Git 仓库在哪；
- 默认分支；
- 服务属于什么业务领域；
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

- 同步 API；
- 异步事件；
- 消费方；
- 提供方。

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

详细门禁由 `.agents/policies/environment-gates.md` 定义。

---

## 9.4 `domains/`

描述长期业务领域知识。

例如：

```text
docs/system/domains/member.md
docs/system/domains/order.md
docs/system/domains/payment.md
```

这里解释业务领域，而不是复制服务 README。

---

# 10. 总体架构、详细设计、技术提案与架构决策记录

## 总体架构

`docs/architecture/`

描述：

> 系统现在整体是什么样。

例如：

- 总体架构；
- 核心组件；
- 关键数据流；
- 部署拓扑；
- 智能体工程工作区总体设计。

---

## 详细设计

`docs/design/`

描述：

> 某个长期存在的系统或模块具体怎么设计。

详细设计的生命周期通常长于单个工作项。

---

## 技术提案

`docs/rfcs/`

表示：

> 尚在讨论的技术提案。

RFC 记录候选方案和讨论。

---

## 架构决策记录

`docs/adr/`

表示：

> 已经确定的重要技术决策以及当时为什么这么决定。

典型关系：

```text
实施项 / 问题
      ↓
RFC（必要时）
      ↓
决策
      ↓
ADR
      ↓
实现
```

跨服务或工作区 ADR 位于：

`docs/adr/`

单服务内部 ADR 可以位于：

`repos/<service>/docs/adr/`

ADR 不覆盖历史。

方案发生变化时新增 ADR，并建立 Supersedes 关系。

---

# 11. 工作项模型

所有进入研发体系的工作统一叫 Work Item。

```text
工作项（Work Item）
├── 需求（Requirement）
├── 缺陷（Bug）
├── 事故（Incident）
├── 技术债（Tech Debt）
└── 维护（Maintenance）
```

---

# 12. 需求

需求（Requirement）是新业务需求或新能力。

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

- 目标；
- 范围；
- 非目标；
- 约束；
- 验收标准；
- 候选服务；
- 已确认受影响服务；
- 依赖图；
- 风险；
- 待解决问题。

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
- 契约；
- 测试策略；
- 发布顺序。

### `plans/<issue-id>-<service>.md`

保存某个服务级实施项的详细实施计划。

### `release/`

保存这个 Work Item 最终作为整体发布时的信息。

不是所有工作项都强制存在发布文件；只有真正涉及部署时才需要。

---

# 13. 缺陷

缺陷（Bug）是已经存在的功能缺陷，但不一定是线上事故。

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

缺陷工作流重点：

```text
缺陷（Bug）
→ 收集证据
→ 复现
→ 根因分析
→ 回归测试
→ 修复计划
→ 编码
→ 测试
→ PR
→ CI
→ 评审
→ 环境推进
```

---

# 14. 事故

事故（Incident）是生产环境线上故障或严重异常。

不能使用普通需求工作流代替。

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

其中 `postmortem.md` 是该事故复盘正文的唯一事实源。

事故处理的核心区别：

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

事故后续事项仍只能按实际性质映射为需求、缺陷、事故、技术债或维护，不新增监控改进、架构改进等工作项类型。

---

# 15. 技术债

用于：

- 技术债；
- 重构；
- 长期工程质量问题；
- 现有实现逐步淘汰。

它仍然经过：

```text
分析
→ Issue
→ Plan
→ 开发
→ 测试
→ 评审
→ 环境推进
```

但验收标准更偏工程指标而不是产品行为。

---

# 16. 维护

用于：

- 依赖升级；
- 运行时升级；
- 工程配置维护；
- 非产品功能性质的系统维护。

不得因为是维护工作就绕过：

- 测试；
- CI；
- 评审；
- 兼容性；
- 环境门禁。

---

# 17. 需求自动分析流程

用户提供需求后，智能体不应立即编码。

流程：

```text
需求（Requirement）
     ↓
读取 docs/system
     ↓
理解业务领域
     ↓
读取架构文档与 ADR
     ↓
候选服务
     ↓
检查 repos/*
     ↓
确认受影响服务
     ↓
澄清 / 决策
     ↓
实施项拆分
     ↓
规划
     ↓
就绪定义
     ↓
开发
```

---

# 18. 澄清与决策

两个状态必须区分。

## 需要澄清（`NEEDS_CLARIFICATION`）

表示：

> Agent 还不知道用户到底想要什么。

例如：

- 取消任务后是否允许恢复？
- 积分失败是否展示给用户？
- 某个业务状态的定义缺失。

---

## 需要决策（`NEEDS_DECISION`）

表示：

> 需求已经理解，但存在需要用户拥有决策权的重要选择。

例如：

- 是否允许破坏性变更；
- 是否引入新基础设施；
- 两个架构方案都有明显长期影响。

---

# 19. 人工决策格式

Agent 询问用户时必须尽量降低用户认知负担。

标准格式：

```text
需要决策

问题：
...

背景：
...

方案 A：
...

优点：
...

缺点：
...

方案 B：
...

优点：
...

缺点：
...

建议方案：
...

建议理由：
...

影响：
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

# 20. 实施项模型

需求跨多个微服务时，一个需求应拆成多个服务级实施项。

同一工作项可以针对同一个服务拆出多个独立实施项。每个实施项一一对应自己的计划、分支、工作树和合并请求。

例如：

```text
REQ-001
会员购买成功后发放积分

├── ISSUE-001 order-service
├── ISSUE-002 points-service
└── ISSUE-003 notification-service
```

每个 Issue 必须尽量：

- 小型；
- 独立；
- 可测试；
- 可评审。

Issue 应至少包含：

- 编号；
- 标题；
- 父工作项；
- 受影响服务；
- 目标；
- 范围；
- 非目标；
- 验收标准；
- 依赖；
- 状态。

如果使用 GitHub / GitLab 实施项，可将本地实施项规格同步到外部跟踪系统。

本地工作项仍保存需求上下文和规格；实际外部实施项状态可以由对应平台作为执行状态来源。

---

# 21. 计划模型

Plan 回答：

> 这个 Issue 准备怎么实现，以及怎么证明它实现正确。

Plan 至少包含：

- Issue；
- 上下文；
- 范围；
- 非目标；
- 现有架构；
- 技术方案；
- 受影响模块；
- 接口、事件或数据库变更；
- 实施步骤；
- 错误处理；
- 测试计划；
- 迁移；
- 回滚；
- 风险；
- 相关 ADR；
- 完成定义。

测试方案是 Plan 的组成部分。

没有测试计划的复杂实施计划不完整。

---

# 22. 多仓库工作区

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

工作区不使用 Git 子模块管理 `repos/` 或 `worktrees/`。`repos/<service>/` 是独立克隆；外层工作区 Git 不跟踪其中代码，也不把服务仓库登记为 gitlink。

模型是：

```text
逻辑：
多仓库

物理工作空间：
统一工作区
```

Agent 从 Workspace 根目录执行，因此可以同时读取多个服务。

---

# 23. `repos/` 与 `worktrees/`

## 基准仓库区

定位：

> 系统真实代码和基准视图。

Agent 使用它：

- 搜索代码；
- 理解现有实现；
- 验证系统文档；
- 做影响分析；
- 查看服务内部智能体规则、说明、架构决策记录和详细设计；
- 确定当前默认分支状态。

默认不直接在这里进行 Work Item 开发。

---

## 开发工作树区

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

同一工作项可以针对同一服务拆出多个实施项。每个实施项必须拥有独立计划、分支、工作树和合并请求；并行实施项不得共享可写工作树。

---

# 24. Git 开发规范

核心规则：

1. `main` / 默认分支保持稳定。
2. 禁止直接在默认分支开发。
3. 一个服务级 Issue 使用独立分支。
4. 并行智能体使用独立工作树。
5. 提交使用约定式提交规范。
6. 一个提交尽量对应一个逻辑修改。
7. 合并请求必须关联工作项和实施项。
8. CI 未通过不得合并。
9. 禁止对共享默认分支强制推送。
10. 公共历史出问题优先创建还原提交，而不是改写历史。

分支示例：

```text
feature/REQ-001-ISSUE-001-order-service
fix/BUG-023-ISSUE-001-order-service
hotfix/INC-007-ISSUE-001-payment-service
refactor/TECH-015-ISSUE-001-cache-service
chore/MAINT-003-ISSUE-001-order-service
```

---

# 25. 测试模型

测试贯穿整个开发生命周期。

不是：

```text
代码
→ 最后补测试
```

而是：

```text
Issue
  └── 验收标准
       ↓
Plan
  └── 测试计划
       ↓
代码 + 测试
       ↓
PR
  └── 测试结果
       ↓
CI
```

---

# 26. 测试层级

根据变更范围使用：

### 单元测试

验证小范围代码逻辑。

### 服务内集成测试

验证单服务内部组件之间协作。

### 契约测试

验证服务之间的接口或事件模式及消费者兼容性。

### 跨服务集成测试

验证多个微服务组合。

### 端到端测试

从用户 / 业务入口跑完整链路。

### 回归测试

修复缺陷或事故时，应证明问题不会重新出现。

### 场景测试

验证需求的业务验收标准。

---

# 27. 排错工作流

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

# 29. 排错原则

失败后第一步不是改代码。

标准动作：

1. 记录失败命令；
2. 记录相关错误；
3. 找第一处可操作的错误；
4. 判断是否可复现；
5. 缩小失败范围；
6. 检查环境与依赖；
7. 检查相关最近改动；
8. 建立假设；
9. 最小验证；
10. 找到根因；
11. 添加回归测试；
12. 修复；
13. 分层验证。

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
3 次主要有效假设或修复尝试
```

超过预算后进入：

`NEEDS_DECISION`

此时必须向用户提供：

- 问题；
- 复现；
- 证据；
- 已排除内容；
- 已尝试方案；
- 当前最可能的根因；
- 建议。

不能只输出：

> 我解决不了。

---

# 31. 评审工作流

开发者完成：

```text
实现
↓
测试
↓
自我评审
↓
PR
↓
评审智能体
```

评审智能体尽量不参与原始实现。

评审者检查：

- 正确性；
- 架构；
- Plan；
- 需求；
- 接口或事件兼容性；
- 错误处理；
- 并发；
- 安全；
- 性能；
- 测试；
- 向后兼容性；
- 范围蔓延。

如果：

```text
要求修改
```

则：

```text
评审者
↓
开发者修复
↓
测试
↓
CI
↓
重新评审
```

直到没有阻塞性发现。

合并请求必须在持续集成和评审均通过后合并。后续构建使用实际进入目标默认分支的最终源代码提交，而不是合并请求头部的临时提交。

本地和合并请求持续集成阶段出现的构建是验证构建，不产生可向环境推进的权威制品。

---

# 32. 持续集成循环

PR 创建以后：

```text
CI
├── 代码检查
├── 构建
├── 单元测试
├── 集成测试
├── 契约测试
└── 其他适用检查
```

CI 失败：

```text
CI FAIL
↓
读取失败信息
↓
收集证据
↓
排错
↓
修复
↓
本地验证
↓
推送
↓
重新运行 CI
```

CI 失败时不得继续环境推进。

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

Agent 可以自动推进，但必须满足每个环境的门禁。

---

# 34. 本地环境

主要用途：

- 开发；
- 构建；
- 代码检查；
- 单元测试；
- 服务内集成测试；
- 本地场景测试；
- 基础验证。

达到 `LOCAL_READY` 后才进入 Daily。

典型门禁：

- 构建：`PASS`；
- 代码检查：`PASS`；
- 单元测试：`PASS`；
- 集成测试：`PASS`；
- 相关服务可启动；
- 迁移验证通过（如适用）。

---

# 35. 日常环境

用于日常集成环境。

主要验证：

- 多服务联合部署；
- 健康检查；
- 契约测试；
- 集成测试；
- 需求场景测试；
- 基础跨服务链路。

如果工作项涉及多个服务，不能仅因为一个服务部署成功就标记 `DAILY_READY`。

必须等待所有相关服务和必要的跨服务验证完成。

---

# 36. 预发环境

预发环境应尽量接近生产环境。

主要验证：

- 部署；
- 健康检查；
- 冒烟测试；
- E2E；
- 回归测试；
- 兼容性验证；
- 数据库迁移；
- 回滚计划；
- 必要的监控检查。

只有达到 `STAGING_READY` 后才能请求生产批准。

---

# 37. 生产环境

默认：

```text
STAGING_READY
↓
PRODUCTION_APPROVAL_REQUIRED
↓
人工批准
↓
PRODUCTION_DEPLOYING
```

原则：

> 生产部署执行可以自动，但生产授权默认由人工完成。

生产部署后必须继续：

```text
部署
↓
健康检查
↓
冒烟测试
↓
指标与错误检查
↓
业务验证
↓
稳定性观察
↓
DONE
```

如果生产验证失败，按照部署、回滚或事故相关工作流处理。

---

# 38. 一次构建，推进同一制品

一个服务版本应：

```text
PR
↓
CI
↓
评审
↓
合并
↓
目标默认分支最终源代码提交
↓
构建一次
↓
不可变制品
↓
Daily
↓
Staging
↓
Production
```

不得：

```text
Daily 构建 A
Staging 构建 B
Production 构建 C
```

然后认为它们是同一版本。

环境推进的是同一个已经验证过的制品。

发布清单必须记录目标默认分支、最终源代码提交、制品标识和摘要。任何新提交都产生新制品，旧制品的环境验证不得自动继承。

---

# 39. 多服务发布顺序

跨服务需求需要考虑：

- 消费方优先；
- 提供方其次；
- 向后兼容性；
- 数据库迁移；
- 事件版本；
- API 版本；
- 回滚顺序。

开发依赖和发布依赖不是同一概念。

契约确定后，多个服务可以并行开发，即使其中一个服务最终需要先部署。

---

# 40. 发布信息

发布信息不作为顶层目录。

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
- 每个服务的提交与制品；
- 目标默认分支、合并后最终源代码提交和制品摘要；
- 发布顺序；
- 当前环境状态。

## rollout.md

记录：

- 部署顺序；
- 兼容性；
- 迁移；
- 回滚；
- 环境推进。

## verification.md

记录：

- Daily 验证；
- Staging 验证；
- Production 验证；
- 最终结果。

不涉及部署的 Work Item 可以没有 `release/` 内容。

---

# 41. 事故与环境流程

当前没有紧急发布快捷流程。在明确的紧急策略获得批准并实现前，事故必须经过现有测试、持续集成、评审、环境门禁和生产批准，不得因为“这是线上问题”自行绕过测试和审批。

---

# 42. 服务边界

Agent 分析或修改微服务时，应尊重已有服务边界。

默认禁止为了快速实现而：

- 跨服务直接修改其他服务数据库；
- 建立不合理共享数据库耦合；
- 绕过现有 API / 事件边界；
- 将属于一个领域的数据所有权随意转移。

如果现有架构确实如此，以真实代码和已有 ADR 为准。

如果需要改变服务边界，应进入重大架构决策流程。

---

# 43. 技能体系

技能分类建议：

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

# 44. 源代码管理技能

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

- 克隆或获取仓库；
- 查看仓库状态；
- 创建分支；
- 创建工作树；
- 清理工作树；
- 提交；
- 变基；
- 推送；
- PR。

---

# 45. 开发技能

例如：

```text
development/
├── build/
├── lint/
└── service-run/
```

不同微服务可以有自己的服务专用技能。

---

# 46. 测试技能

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

技能应支持返回结构化结果，便于工作流判断是否通过门禁。

---

# 47. 诊断技能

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

如果日志、指标、链路追踪、数据库等真实平台尚未接入：

- 不伪造结果；
- 定义接口；
- 提供接入说明；
- 明确当前不可真实执行。

---

# 48. 架构技能

例如：

```text
architecture/
├── impact-analysis/
├── dependency-analysis/
├── api-analysis/
└── compatibility-analysis/
```

用于：

- 从需求推导候选服务；
- 分析服务依赖；
- 检查接口或事件契约；
- 检查跨服务兼容性。

---

# 49. 基础设施技能

例如：

```text
infrastructure/
├── database/
├── docker/
└── kubernetes/
```

仅在项目真实需要且能够接入时实现。

技能不保存真实密钥。

---

# 50. 交付技能

例如：

```text
delivery/
├── deploy/
├── verify/
├── rollback/
└── production-check/
```

用于环境推进和发布。

---

# 51. 服务专属技能

全局技能位于：

`.agents/skills/`

如果某个微服务有特殊能力，例如支付回调模拟，可以在服务仓库内提供：

```text
repos/payment-service/
└── .agents/
    └── skills/
        ├── payment-sandbox/
        └── callback-replay/
```

全局技能描述通用能力。

服务技能描述服务特殊能力。

不要维护重复实现的同名技能覆盖关系。

---

# 51.1 文档维护

当用户表达“记录、沉淀、保存到文档、更新项目知识”等意图时，Agent 自行执行：

```text
内容分类
↓
查找现有唯一事实源
↓
优先更新现有文档
↓
更新
↓
检查关联文档
↓
一致性评审
↓
提交
```

文档策略固定路由：

| 内容 | 唯一事实源 |
|---|---|
| 系统事实 | `docs/system/` |
| 总体架构 | `docs/architecture/` |
| 详细设计 | `docs/design/` |
| 讨论方案 | `docs/rfcs/` |
| 重要技术决策 | `docs/adr/` |
| 测试规范 | `docs/testing/` |
| 运维操作 | `docs/runbooks/` |
| 工作项 | `work/<type>/<id>/` |
| 单服务内部知识 | `repos/<service>/docs/`，实际修改在对应 Issue Worktree 中完成 |

已有唯一事实源时必须优先更新，不得为了维护方便创建重复 Markdown。新信息与现有设计冲突时进入 `ASK_HUMAN`，不得静默覆盖。

文档标题、正文、表格说明和人类可读描述默认使用中文；文件名、路径、命令、代码、Schema 字段、协议状态和外部系统固有标识保持原值，避免破坏机器接口。

文档技能位于：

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

# 52. 智能体执行顺序

处理一个 Work Item 时，默认上下文获取顺序：

```text
1. AGENTS.md
2. 本架构文档
3. 对应工作流
4. 适用策略
5. Work Item
6. docs/system/
7. 架构 / 详细设计 / ADR
8. repos/
9. Issue / Plan
10. 需要的 Skill
11. worktrees/
```

目的：

> 先知道规则和系统，再理解任务，再检查代码，最后实施。

---

# 53. 需求端到端状态机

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

# 54. 开发循环

```text
Issue
↓
Plan
↓
Branch
↓
Worktree
↓
实现
↓
测试
├── PASS
│    ↓
│ 自我评审
│
└── FAIL
     ↓
 排错
     ↓
 修复
     ↓
 重新测试
```

---

# 55. 持续集成循环

```text
PR
↓
CI
├── PASS
│    ↓
│ 评审
│
└── FAIL
     ↓
 诊断
     ↓
 修复
     ↓
 推送
     ↓
 重新运行 CI
```

---

# 56. 评审循环

```text
评审者
├── PASS
│    ↓
│ 就绪
│
└── 要求修改
     ↓
 开发者
     ↓
 修复
     ↓
 测试
     ↓
 CI
     ↓
 重新评审
```

---

# 57. 环境推进循环

```text
LOCAL
↓ 门禁
DAILY
↓ 门禁
STAGING
↓ 门禁
PRODUCTION_APPROVAL
↓
PRODUCTION
↓ 验证
DONE
```

任一环境失败：

```text
环境验证 FAIL
↓
排错
↓
修复
↓
测试 / CI
↓
重新部署当前环境
↓
重新验证
```

不是无条件从最开始重跑全部流程。

---

# 58. 就绪定义

工作项或实施项进入实现前，至少应满足适用条件：

- 目标明确；
- 范围明确；
- 验收标准明确；
- 影响服务已确认；
- Plan 已生成；
- 测试计划已生成；
- 关键依赖已识别；
- 阻塞项已处理；
- 必要的重大决策已完成。

不满足时不得假装 READY。

---

# 59. 完成定义

Work Item 只有在适用条件全部满足时才算完成：

- 验收标准满足；
- Plan 完成；
- 代码实现完成；
- 单元测试通过；
- 集成测试通过；
- 适用的契约、端到端、回归和场景测试通过；
- CI 通过；
- 自我评审完成；
- 评审智能体发现的阻塞问题已解决；
- 必要文档更新；
- 必要 ADR 更新；
- 环境门禁通过；
- 涉及生产发布的工作项已完成发布后验证。

---

# 60. 唯一事实源原则

不同信息有不同事实来源。

### 架构规则

`docs/architecture/` + `docs/adr/`

### 系统全局知识

`docs/system/`

### 智能体执行规则

`.agents/`

### 工作项上下文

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
- 如果涉及架构变化则按 ADR / 决策流程处理。

---

# 61. 外部系统接入原则

可能涉及：

- GitHub / GitLab；
- CI；
- Kubernetes；
- 日志平台；
- 指标平台；
- 链路追踪平台；
- 数据库；
- 发布平台。

框架必须允许通过技能接入这些系统。

如果当前环境没有凭证或连接：

1. 不得声称已经完成真实操作；
2. 不得伪造持续集成、部署或日志查询结果；
3. 应保留清晰的技能接口；
4. 可以提供模拟结果或示例；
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

# 63. 智能体的核心工作理念

这套框架不是让 Agent：

> 接到 Prompt 后直接开始写代码。

而是让 Agent 按照工程状态机工作：

```text
理解
↓
分析
↓
规划
↓
决策
↓
实现
↓
测试
↓
排错
↓
评审
↓
集成
↓
环境推进
↓
验证
```

用户负责提供目标和关键决策。

Agent 负责尽可能多的工程执行。

---

# 64. 最终端到端模型

```text
                       工作项
                        │
                        ↓
                     接收
                        │
                        ↓
                    系统分析
                        │
                        ↓
                    影响分析
                        │
                        ↓
                    澄清 / 决策
                        │
                        ↓
                    实施项拆分
                        │
                        ↓
                      规划
                        │
                        ↓
                    就绪定义
                        │
                        ↓
          ┌────────── 服务实施项 ──────────┐
          │               │                │
          ↓               ↓                ↓
     实施项工作树      实施项工作树      实施项工作树
          │               │                │
        开发者           开发者           开发者
          │               │                │
     代码 + 测试      代码 + 测试      代码 + 测试
     本地验证          本地验证          本地验证
          │               │                │
          └───────────────┬────────────────┘
                          ↓
                       PR / CI
                          ↓
                         评审
                          ↓
                         合并
                          ↓
                 默认分支最终源代码提交
                          ↓
                        构建一次
                          ↓
                       不可变制品
                          ↓
                        Daily
                          ↓
                       Staging
                          ↓
                       生产批准
                          ↓
                     Production
                          ↓
                         验证
                          ↓
                         DONE
```

---

# 65. 实现一致性要求

Codex 或其他智能体实现本框架时，必须在完成前进行架构一致性评审。

至少逐项检查：

- 顶层目录是否符合本文档；
- 是否错误新增已排除目录；
- `.agents/` 是否严格采用工作流、策略、角色、模板和技能；
- 是否包含文档工作流、文档策略、文档维护者角色和文档一致性检查；
- 系统知识是否位于 `docs/system/`；
- ADR 是否位于 `docs/adr/`；
- 实施项、计划和发布信息是否位于对应工作项；
- `repos/` 是否保持多仓库；
- `repos/` 和 `worktrees/` 是否未使用 Git 子模块；
- 是否禁止直接在 `repos/` 做 Work Item 开发；
- `worktrees/` 是否作为施工区；
- 同一工作项和服务的多个实施项是否拥有独立计划、分支、工作树和合并请求；
- 需求、缺陷和事故是否具有不同工作流；
- 是否包含自动 Issue / Plan 生成逻辑；
- 是否仍然只有需求、缺陷、事故、技术债和维护五类工作项；
- 是否实现人工澄清与决策边界；
- 是否包含测试、排错、持续集成和评审循环；
- 是否支持本地、日常、预发和生产环境；
- 生产环境是否默认人工批准；
- 事故是否不存在未批准的紧急快捷门禁；
- 事故复盘正文是否未在 `docs/postmortems/` 重复维护；
- 制品是否由合并后进入目标默认分支的最终源代码提交构建一次并按同一摘要推进；
- 初始化（Bootstrap）是否仅用于首次工作区机制建设；
- 文档维护是否先查找并优先更新现有唯一事实源，冲突时进入 `ASK_HUMAN`；
- 技能内部是否可以自带脚本目录；
- 是否避免伪造尚未接入的外部系统能力。

存在无法解释的偏差时，不得宣称实现完成。
