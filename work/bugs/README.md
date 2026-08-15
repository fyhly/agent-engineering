# Bugs

Bug 用于已经存在但不一定属于生产事故的功能缺陷。实例目录以 `bug.md` 保存现象、期望和影响，以 `investigation.md` 保存证据、复现、根因假设和结论。

修复应优先添加能在修复前失败的 Regression Test，再完成 Issue、Plan、代码、测试、PR、CI、Review 和适用环境 Gate。不能通过弱化测试制造绿色结果。
