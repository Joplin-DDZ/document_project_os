# 系统总览

- 文档类型：架构知识
- 阅读级别：条件必读
- 更新策略：受控更新
- 责任角色：Knowledge Agent / Architect
- 最后更新：2026-03-26

## 01. 当前代码分层

- `stock/lib/core/`：配置、平台能力、共享组件
- `stock/lib/features/market_data/`：行情能力
- `stock/lib/features/watchlist/`：观察列表能力
- `stock/lib/features/floating_overlay/`：悬浮展示能力

## 02. 任务与知识的关系

- 用户任务进入 `runtime/tasks/`
- 任务扫描知识库后实施
- 稳定结论再回写知识库
