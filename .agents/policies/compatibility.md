# 兼容性策略（Compatibility Policy）

- 每份受影响的 Plan 都必须识别 API、Event、数据库、配置、Runtime 和 Artifact 的兼容性。
- 优先先做向后兼容的扩展，再执行移除；无法保持兼容时，必须为公共 Contract 建立版本。
- 必须区分开发依赖和发布顺序。
- 必须考虑先消费者（Consumer First）、后生产者（Producer Second）、数据库扩展 / 迁移 / 收缩、Event / API 版本化，以及逆序回滚。
- 破坏性变更（Breaking Change）或无法解决的兼容性权衡必须进入 `ASK_HUMAN`。
- 跨服务推进前必须具备 Contract 和兼容性证据。
