# 009 Reading Pack

- 文档类型：阅读包
- 阅读级别：参考阅读
- 更新策略：实时更新
- 责任角色：Coordinator / Agent
- 最后更新：2026-04-01

## 01. 生成信息

- 任务 ID：009
- 任务名称：Win11风格UI改造
- 触发事件：context_scanned
- 生成时间：2026-04-01

## 02. 固定必读

| 序号 | 文档 | 原因 |
|------|------|------|
| 01 | `/project-os/INDEX.md` | Project OS 根结构 |
| 02 | `/project-os/core/INDEX.md` | 通用规范与约束 |
| 03 | `/project-os/runtime/INDEX.md` | 运行时域职责 |
| 04 | `/project-os/runtime/workflow/runtime-contract.md` | 运行时字段和门禁 |
| 05 | `/project-os/core/sub-agent-workflow.md` | 子Agent委托协议 |
| 06 | `/project-os/runtime/tasks/008-natural-gradient-bg/closure.md` | 任务008完成状态 |
| 07 | `/project-os/knowledge-base/components/COMP-CORE-002-glass-container-widget.md` | 毛玻璃组件规范 |

## 03. 目标快照

- 模块：所有模块（floating_overlay, shared_widgets, watchlist, market_data）
- 知识 Feature：1
- 组件：COMP-CORE-002
- 改造目标：Win11风格（毛玻璃 + 8px圆角）

## 04. 当前UI状态

基于任务008的完成状态：

| 组件 | 当前值 | Win11目标值 |
|------|--------|-------------|
| GlassContainer borderRadius | 20.0 | **8.0** |
| CardTheme borderRadius | 20 | **8** |
| Button borderRadius | 12 | 8-12 |
| 毛玻璃 blurSigma | 10.0 | 可能需要调整 |

## 05. 阅读备注

- 本任务基于任务008的完成状态，聚焦于圆角改造
- 需要修改 `stock/lib/core/shared_widgets/glass_container.dart`
- 需要修改 `stock/lib/core/config/app_theme.dart`
- 需要确保全局一致性
