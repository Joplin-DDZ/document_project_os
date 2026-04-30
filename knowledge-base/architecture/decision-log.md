# 决策记录

- 文档类型：架构知识
- 阅读级别：参考阅读
- 更新策略：受控更新
- 责任角色：Knowledge Agent / Architect
- 最后更新：2026-03-26

## 01. 已确认决策

- Project OS 重构为 `core / knowledge-base / runtime` 三域
- 任务实例从知识库中解耦，不再把知识 Feature 当执行容器
- 真实运行时状态只保存在运行时任务文档中
