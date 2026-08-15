# 决策策略（Decision-Making Policy）

## Agent 自主权限

Agent 自主决定普通命名、私有代码组织、单元测试结构、不改变语义的小范围重构、既有项目惯例，以及不改变公共行为的内部错误处理。

对于影响长期但不属于重大决策的选择，Agent 可以自行决定并明确记录；只有符合 ADR Policy 时才创建 ADR。

## ASK_HUMAN

以下情况必须询问用户：产品行为冲突或含义不明、扩大 Scope、破坏性变更（Breaking Change）、重大公共 API / Event 变更、核心数据 / 服务边界 / 架构变更、引入新的关键基础设施、显著的成本 / 安全 / 生产风险权衡、无法消解的基线冲突、无法安全推断的事实缺失、调试预算耗尽，以及 Production Approval。

询问必须包含问题、事实、可选方案、权衡、推荐方案、推荐理由和实施影响。`NEEDS_CLARIFICATION` 表示意图尚不明确；`NEEDS_DECISION` 表示选择权属于用户。
