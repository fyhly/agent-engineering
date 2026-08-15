# Testing

本目录保存跨 Workspace 的测试策略和规范。服务测试代码及服务专属说明属于各自服务仓库；某个 Issue 的具体 Test Plan 属于父 Work Item 的 `plans/`。

全局策略应覆盖 Unit、Service Integration、Contract、Cross-Service Integration、E2E、Regression 和 Scenario Test，并明确各层适用环境、证据和 Gate。不得通过删除、Skip、弱化断言、吞异常或不合理增加 Timeout 制造通过。
