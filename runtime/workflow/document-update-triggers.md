# Runtime 文档更新触发规则

- 文档类型：约束
- 阅读级别：固定必读
- 更新策略：冻结
- 可修改区域：附录、示例
- 禁止修改：事件与文档映射
- 责任角色：Coordinator / Agent
- 最后更新：2026-03-26

## 01. 触发规则

- 任务创建后，必须生成 `reading-pack.md`
- 进入 `clarifying` 时，必须更新 `clarification.md`
- 进入 `implementing` 前，必须更新 `plan.md`
- 进入 `reviewing` 前，必须更新 `implementation.md`
- 进入 `validating` 前，必须更新 `review.md`
- 进入 `knowledge_syncing` 前，必须更新 `validation.md`
- 进入 `closed` 前，必须更新 `knowledge-sync.md` 和 `closure.md`
- 如果任务引入稳定知识变更，必须同步更新 `knowledge-base` 中对应目录
