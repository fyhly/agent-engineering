---
name: database-query
description: 通过外部提供方执行已明确授权的只读诊断数据库查询。在故障排查需要真实数据库证据，且数据库、环境、查询和只读授权均已明确时使用。
---

# 数据库查询

仅将此 Skill 用于诊断性只读查询。绝不要把凭据放入参数或证据，也绝不要把 Fixture 表述为真实数据库结果。

在接入真实提供方适配器之前，调用共享 Contract 校验器：

```bash
python3 .agents/skills/infrastructure/external-adapter/scripts/adapter_stub.py \
  db-query \
  --provider <provider> \
  --service <service> \
  --environment <daily|staging|production> \
  --database <database-id> \
  --query <read-only-query> \
  --evidence read-only-query=<authorization-reference>
```

缺少只读授权时返回 `BLOCKED`。在接入真实数据库适配器之前，即使请求完整也保持 `NOT_CONFIGURED`。未来的任何适配器都必须单独强制只读执行，并返回提供方查询 ID。
