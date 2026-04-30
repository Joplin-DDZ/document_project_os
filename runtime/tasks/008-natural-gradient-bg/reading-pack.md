# 008 Reading Pack

- 文档类型：阅读包
- 阅读级别：参考阅读
- 更新策略：实时更新
- 责任角色：Coordinator / Agent
- 最后更新：2026-04-01

## 01. 生成信息

- 任务 ID：008
- 任务名称：自然渐变背景改造
- 触发事件：context_scanned
- 生成时间：2026-04-01

## 02. 固定必读

| 序号 | 文档 | 原因 |
|------|------|------|
| 01 | `/project-os/INDEX.md` | 先建立 Project OS 根结构 |
| 02 | `/project-os/core/INDEX.md` | 理解通用规范与约束 |
| 03 | `/project-os/runtime/INDEX.md` | 理解运行时域职责 |
| 04 | `/project-os/runtime/workflow/runtime-contract.md` | 理解运行时字段和门禁 |
| 05 | `/project-os/runtime/workflow/state-machine-rules.md` | 理解主流转和回退规则 |
| 06 | `/project-os/knowledge-base/components/COMP-CORE-002-glass-container-widget.md` | 理解毛玻璃组件规范 |
| 07 | `/project-os/runtime/tasks/007-glass-ui/closure.md` | 理解任务007的完成状态 |

## 03. 目标快照

- 模块：floating_overlay / shared_widgets / watchlist
- 知识 Feature：1
- 组件：COMP-CORE-002
- 改造目标：自然渐变背景（天空蓝+日落橙+薰衣草紫）

## 04. 阅读备注

- 本任务基于任务007的完成状态，聚焦于背景渐变改造
- 需要修改 `stock/lib/core/config/app_theme.dart` 中的 `gradientBackground`
- 需要确保渐变与毛玻璃卡片协调，不影响通透感
