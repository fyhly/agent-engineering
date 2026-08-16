# 事故工作流（Incident Workflow）

## 契约

| 字段 | 内容 |
|---|---|
| 输入 | 检测信号、生产影响、时间线、环境证据和已知变更 |
| 角色 | 分析者（Analyst）/ 排错者（Debugger）负责响应 → 架构师（Architect）/ 规划者（Planner）负责修复方案 → 开发者（Developer）/ 测试者（Tester）→ 评审者（Reviewer） |
| 策略 | 生产安全（Production Safety）、排错（Debugging）、测试（Testing）、部署（Deployment）、回滚（Rollback）、环境门禁（Environment Gates） |
| 模板 | Incident、Issue、Plan、Decision、Postmortem、Release |
| 输出 | 分诊、止血和稳定性证据、根因、永久修复、发布验证及适用的 Postmortem |

## 流程

```text
检测 → 分诊 → 影响评估 → 调查
→ 止血（必要时）→ 服务稳定 → 根因分析
→ 修复 Plan → 代码 + 回归测试 → PR → CI → Review → Merge
→ Release → 生产验证 → 已解决 → Postmortem（严重事故）
```

止血（Mitigation）用于恢复服务，不能取代永久修复。不存在紧急发布（Emergency Release）捷径：现有测试、CI、Review、环境 Gate 和生产批准仍属必须项。

Incident 中的 `postmortem.md` 是事故复盘正文。`docs/postmortems/` 只可包含跨 Incident 的长期知识或链接，不得复制正文。后续工作必须映射到现有五类 Work Item 之一。

## 门禁（Gate）

进入根因分析前必须证明服务已稳定；事故解决需要永久修复及生产证据。严重 Incident 必须在 Work Item 完成前产出适用的 Postmortem。

## 失败处理

不安全的止血、缺少授权或无法获取生产证据时返回 `BLOCKED/ASK_HUMAN`。任何技术或 Gate 失败都进入 Troubleshooting；任何失败都不得启用 Emergency 绕过机制。
