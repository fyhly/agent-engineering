# Maintenance

Maintenance 用于依赖升级、Runtime 升级、工程配置维护和其他非产品功能维护。实例以 `maintenance.md` 保存维护对象和目标，以 `analysis.md` 保存版本差异、兼容风险、影响范围和回滚条件。

Maintenance 不得绕过 Tests、CI、Review、Compatibility 或适用 Environment Gate；未连接的真实外部系统必须返回 `NOT_CONFIGURED`，不能伪造成功。
