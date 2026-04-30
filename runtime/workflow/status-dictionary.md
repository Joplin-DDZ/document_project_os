# Runtime Status Dictionary

- 文档类型：约束
- 阅读级别：固定必读
- 更新策略：冻结
- 可修改区域：附录、示例
- 禁止修改：状态名称、状态含义
- 责任角色：Coordinator / Agent
- 最后更新：2026-03-26

## 01. 运行时任务状态

| 状态 | 含义 |
|------|------|
| `received` | 用户刚下发任务 |
| `context_loading` | 正在扫描知识库和构建阅读包 |
| `clarifying` | 存在关键歧义，等待用户决策 |
| `planned` | 上下文已明确，可进入实现 |
| `implementing` | 正在实现 |
| `reviewing` | 正在进行代码与逻辑审查 |
| `validating` | 正在验证 |
| `knowledge_syncing` | 正在把稳定结果回写知识库 |
| `blocked` | 因外部阻塞停滞 |
| `paused` | 主动暂停 |
| `cancelled` | 任务取消 |
| `closed` | 任务闭环完成 |
