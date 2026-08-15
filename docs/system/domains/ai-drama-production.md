# AI 漫剧生产（ManClaw）

## 业务目标

ManClaw 支撑以 AI Agent、Skill 和生成能力完成漫剧项目管理、创作会话、素材组织、内容图与画布编排、分镜和媒体生成，以及结果验收。当前系统知识只登记已接入仓库能够证明的边界，不把尚未接入的外部系统推定为本工作区服务。

## 服务边界

| 服务 | 已确认职责 | 数据与状态所有权边界 |
|---|---|---|
| `man-claw-server` | 面向客户端的业务 API 与产品流程编排；负责 Agent 路由、恢复及生成、技能、支付和积分相关编排 | 拥有项目、成员关系、创作会话与消息、内容图、画布、上传元数据、任务跟踪、技能目录和支付订单等产品状态；不拥有外部用户身份、积分余额或真实支付执行 |
| `manbot` | 托管每用户 Nanobot AgentLoop，提供 Agent、Skill、Workspace 和流式对话协议 | 拥有 Agent Runtime、Workspace、Session JSONL、Skill 安装状态和 Replay/Turn 运行状态；不拥有漫剧项目、生产资产或业务会话 Source of Truth |
| `man-test` | 编排 ManClaw 浏览器 E2E Case，执行 Playwright/CDP 自动化并基于页面、Agent 回复和 API/节点证据验收 | 拥有测试 Case、Harness 状态、Artifact Contract、脚本和 Fixture；不拥有生产业务数据 |

## 已确认的跨服务流程

```text
用户 / 前端
→ man-claw-server（业务状态与编排）
→ manbot（Agent Runtime 与流式协议）
→ 外部模型网关 / 模型提供方
```

`man-claw-server` 通过 HTTP 和 per-session WebSocket 使用 `manbot`。`man-test` 通过浏览器和同步 HTTP 验证 ManClaw，并直接消费 `man-claw-server` 的认证、项目、内容图、素材和生成相关接口；当前没有证据证明 `man-test` 直接调用 `manbot`。

## 外部边界

| 外部系统或基础设施 | 已确认关系 | 注册状态 |
|---|---|---|
| `man-claw-client` | ManClaw 前端，也是 `man-test` 的浏览器测试目标 | Repository、默认分支和 Owner 为 `unknown`，暂未注册 |
| `wx-ai-user` | 用户身份、用户组、积分余额和邀请码的外部所有者；`man-claw-server` 为调用方 | Repository 和默认分支为 `unknown`，暂未注册 |
| `man-proxy` | 为 `man-claw-server` 提供生成任务能力，并为 `manbot` 提供模型访问 | Repository 和默认分支为 `unknown`，暂未注册 |
| OpenClaw Runtime | 为 `man-claw-server` 提供另一种 Agent Gateway 与 Skill 管理运行时 | 实际集群拓扑为 `unknown`，暂未注册 |
| MySQL、Redis、OSS、ICE、Diamond、VIPServer/MSE、NAS、OTLP、SchedulerX、支付网关 | 提供持久化、缓存与内部事件、对象和媒体处理、配置发现、文件存储、可观测性、调度及交易执行 | 只确认代码依赖，环境连接和 Owner 为 `unknown` |

## 环境事实

已确认的 Local、Daily 和 Staging 测试目标记录在 `../environments.yaml`。这些地址只表示仓库中声明的目标映射，不证明当前 Workspace 已连接部署、CI 或观测 Provider；所有 `connection_status` 继续保持 `NOT_CONFIGURED`。

## 证据基线

| 服务 | 已验证 Commit | 主要证据入口 |
|---|---|---|
| `man-claw-server` | `e57d9c108fabd985d7535cfd8414263db4355f4c` | `repos/man-claw-server/README.md`、`src/app/bootstrap.py`、`src/app/interfaces/routers/server.py`、`src/app/infrastructure/db/models.py`、`migrations/` |
| `manbot` | `7388b402f79a5489f356f26654589cc188d98f00` | `repos/manbot/README.md`、`docs/architecture/manbot-current-architecture-summary.md`、`src/app/application/agentloop_manager.py`、`src/app/infrastructure/ws_proxy.py` |
| `man-test` | `69fd6c27e55bdd3579bf3bb6e3aeed5a77ee9345` | `repos/man-test/AGENTS.md`、`E2E_README.md`、`.agents/skills/e2e-harness/`、`.agents/skills/run_case/` |

维护这些事实时必须重新检查对应仓库的当前默认分支代码；仓库内部历史设计或过期 README 不得覆盖真实实现。
