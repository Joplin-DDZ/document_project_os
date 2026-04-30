# 009 Win11风格UI改造

- 文档类型：运行时任务
- 阅读级别：固定必读
- 更新策略：受控更新
- 可修改区域：状态行、Task Card、当前理解、阻塞与决策
- 禁止修改：标题结构
- 责任角色：Coordinator / Builder
- 最后更新：2026-04-01

## 01. 当前状态

- 当前状态：closed

## 02. Runtime Task Card

<!-- PROJECT_OS:CARD:START -->
```yaml
entity: runtime_task
id: 9
name: Win11风格UI改造
slug: win11-style
source: user
owner: coordinator
targets:
  modules:
    - floating_overlay
    - shared_widgets
    - watchlist
    - market_data
  knowledge_features:
    - 1
  components:
    - COMP-CORE-002
paths:
  task: /project-os/runtime/tasks/009-win11-style/task.md
  reading_pack: /project-os/runtime/tasks/009-win11-style/reading-pack.md
  clarification: /project-os/runtime/tasks/009-win11-style/clarification.md
  plan: /project-os/runtime/tasks/009-win11-style/plan.md
  implementation: /project-os/runtime/tasks/009-win11-style/implementation.md
  review: /project-os/runtime/tasks/009-win11-style/review.md
  validation: /project-os/runtime/tasks/009-win11-style/validation.md
  knowledge_sync: /project-os/runtime/tasks/009-win11-style/knowledge-sync.md
  closure: /project-os/runtime/tasks/009-win11-style/closure.md
artifacts:
  reading_pack: /project-os/runtime/tasks/009-win11-style/reading-pack.md
gates:
  context_scanned: true
  user_confirmed: false
  plan_ready: true
  review_passed: true
  validation_passed: true
  knowledge_synced: true
required_reads:
  - id: task-008-closure
    path: /project-os/runtime/tasks/008-natural-gradient-bg/closure.md
    reason: 了解任务008的完成状态和现有UI实现
  - id: glass-component
    path: /project-os/knowledge-base/components/COMP-CORE-002-glass-container-widget.md
    reason: 理解毛玻璃组件规范
conditional_reads:
  - id: architecture-decisions
    events:
      - context_scanned
    docs:
      - path: /project-os/knowledge-base/architecture/decision-log.md
        reason: 检查历史决策是否冲突
last_updated: 2026-04-01
```
<!-- PROJECT_OS:CARD:END -->

## 03. 用户目标

将现有 Flutter 项目的 UI 从 iOS 26 风格改造为 **Win11 风格**：
- 毛玻璃效果（Acrylic 风格）
- 圆角从 20px 改为 **8px**（Win11标准）
- 全局应用，作用于所有模块

## 04. 当前理解

- 本次任务目标模块：所有模块
- Win11 风格特征：毛玻璃效果 + 8px 圆角
- 现有实现：iOS 26 风格（borderRadius = 20.0）
- 改造要点：
  - GlassContainer 默认 borderRadius: 20.0 → **8.0**
  - AppTheme cardTheme borderRadius: 20 → **8**
  - 按钮圆角保持或微调

## 05. 阻塞与决策

- 当前阻塞：无
- 若在阅读后发现关键不确定项，转入 `clarifying`
