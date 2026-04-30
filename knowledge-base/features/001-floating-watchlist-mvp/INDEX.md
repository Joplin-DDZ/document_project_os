# 001 悬浮自选股监控 MVP

- 文档类型：知识 Feature 索引
- 阅读级别：条件必读
- 更新策略：受控更新
- 可修改区域：Feature Card、概述、强关联导航、回写记录
- 禁止修改：标题结构
- 责任角色：Knowledge Agent
- 最后更新：2026-04-01

## 01. Feature Card

<!-- PROJECT_OS:CARD:START -->
```yaml
entity: knowledge_feature
id: 1
name: 悬浮自选股监控 MVP
slug: floating-watchlist-mvp
owner: coordinator
modules:
  - floating_overlay
  - watchlist
  - market_data
components:
  - COMP-CORE-001
related_runtime_tasks:
  - 1
  - 2
  - 3
  - 10
  - 6
  - 7
  - 8
  - 9
paths:
  index: /project-os/knowledge-base/features/001-floating-watchlist-mvp/INDEX.md
  overview: /project-os/knowledge-base/features/001-floating-watchlist-mvp/overview.md
  design: /project-os/knowledge-base/features/001-floating-watchlist-mvp/design.md
  constraints: /project-os/knowledge-base/features/001-floating-watchlist-mvp/constraints.md
  change_log: /project-os/knowledge-base/features/001-floating-watchlist-mvp/change-log.md
last_updated: 2026-04-01
```
<!-- PROJECT_OS:CARD:END -->

## 02. 能力概述

该知识 Feature 记录“悬浮自选股监控 MVP”相关的稳定事实，包括能力边界、设计要点、约束和关键变更记录。

## 03. 向下入口

01. `overview.md`
02. `design.md`
03. `constraints.md`
04. `change-log.md`

## 04. 强关联导航

- 关联架构：`../../architecture/module-map.md`
- 关联组件：`../../components/COMP-CORE-001-status-badge-widget.md`
- 关联运行任务：`../../../runtime/tasks/INDEX.md`
