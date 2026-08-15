# System Knowledge

`docs/system/` 保存跨微服务的系统事实，供 Agent 快速建立全局视角。它不替代服务代码，也不保存 Work Item 的临时分析。

## 事实来源

| 文件 | 权威内容 |
|---|---|
| `services.yaml` | 服务注册、仓库位置、默认分支、领域、职责和数据所有权 |
| `dependencies.yaml` | 服务间同步 API、异步事件及消费/提供关系 |
| `environments.yaml` | Local、Daily、Staging、Production 的用途、顺序和连接状态 |
| `domains/` | 长期业务术语、领域边界和跨服务业务知识 |

`docs/system/` 用于定位候选服务；服务的真实实现以 `repos/<service>/` 中的代码为准。分析影响范围时必须先读这里，再检查真实代码。两者冲突时不得静默猜测：先收集代码和历史决策证据；若只是无歧义的文档漂移则修正文档，若涉及产品语义、服务边界、公共 Contract 或架构选择则 `ASK_HUMAN`。

## 维护规则

- 只记录已经确认的服务、依赖、环境和领域事实，不创建示例数据冒充真实配置。
- 服务新增、移除、改名、边界或依赖变化时，在对应 Work Item 中同步更新相关文件。
- `services.yaml` 与 `dependencies.yaml` 使用稳定的服务标识；详细实现留在服务仓库。
- 环境未接入时保持 `connection_status: NOT_CONFIGURED`，不得据此宣称部署或验证成功。
- Domain 文档链接服务和 ADR，不复制 Service README、Issue、Plan 或 Incident 正文。

## YAML 约定

三个 YAML 文件都包含 `schema_version`。空注册表使用 `{}`，未知值应省略或明确标为 `NOT_CONFIGURED`，不得猜测。修改后至少验证 YAML 可解析，并检查所有服务和依赖引用都能在注册表中解析。
