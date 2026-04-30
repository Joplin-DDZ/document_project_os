# Knowledge Base Index

- 文档类型：知识库索引
- 阅读级别：固定必读
- 更新策略：受控更新
- 可修改区域：项目卡片、向下入口、强关联导航
- 禁止修改：标题结构、索引方向
- 责任角色：Coordinator / Knowledge Agent
- 最后更新：2026-03-31

## 01. Project Card

<!-- PROJECT_OS:CARD:START -->
```yaml
entity: project
id: PROJ-STOCK-MONITOR-001
name: flutter_stock_overlay_monitor
display_name: 悬浮股票监控
summary: Flutter 多端悬浮股票监控软件
default_lane: user_task_runtime
owner: coordinator
modules:
  - market_data
  - watchlist
  - floating_overlay
  - alerts
  - settings
  - platform_bridge
paths:
  root_index: /project-os/INDEX.md
  core_index: /project-os/core/INDEX.md
  knowledge_base_index: /project-os/knowledge-base/INDEX.md
  runtime_index: /project-os/runtime/INDEX.md
  project_overview: /project-os/knowledge-base/project/overview.md
  project_glossary: /project-os/knowledge-base/project/glossary.md
  current_status: /project-os/knowledge-base/project/current-status.md
required_reads:
  - id: root-index
    path: /project-os/INDEX.md
    reason: 先建立三域认知
  - id: core-index
    path: /project-os/core/INDEX.md
    reason: 先理解通用规范
  - id: runtime-workflow-index
    path: /project-os/runtime/workflow/INDEX.md
    reason: 理解任务如何流转
  - id: knowledge-base-index
    path: /project-os/knowledge-base/INDEX.md
    reason: 进入项目知识层
active_runtime_task_ids:
  - 3
  - 4
open_questions:
  - 行情源正式接入策略仍需在后续用户任务中确认
last_updated: 2026-03-31
```
<!-- PROJECT_OS:CARD:END -->

## 02. 当前状态

- 当前状态：active
- 当前项目重点：在稳定 Flutter 多端能力的同时，建立可靠的运行时任务体系

## 03. 向下入口

01. `project/overview.md`
02. `project/current-status.md`
03. `architecture/INDEX.md`
04. `features/INDEX.md`
05. `components/INDEX.md`

## 04. 强关联导航

- 当前运行时任务入口：`project-os/runtime/tasks/INDEX.md`
- 当前主知识 Feature：`project-os/knowledge-base/features/001-floating-watchlist-mvp/INDEX.md`

## 05. 活跃运行任务

<!-- PROJECT_OS:PROJECT_ACTIVE_RUNTIME_TASKS:START -->
- `3`：桌面悬浮首页打磨与知识回写，当前状态 `knowledge_syncing`
- `4`：测试任务流程，当前状态 `knowledge_syncing`
<!-- PROJECT_OS:PROJECT_ACTIVE_RUNTIME_TASKS:END -->
