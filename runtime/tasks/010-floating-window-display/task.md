# 010 悬浮窗显示需求

- 文档类型：运行时任务
- 阅读级别：固定必读
- 更新策略：受控更新
- 可修改区域：状态行、Task Card、当前理解、阻塞与决策
- 禁止修改：标题结构
- 责任角色：Coordinator / Builder
- 最后更新：2026-04-30

## 01. 当前状态

- 当前状态：received

## 02. Runtime Task Card

<!-- PROJECT_OS:CARD:START -->
```yaml
entity: runtime_task
id: 010
name: 悬浮窗显示需求
slug: floating-window-display
source: user
owner: coordinator
targets:
  modules:
    - floating_overlay
    - platform_bridge
  knowledge_features:
    - 1
  components:
    - COMP-CORE-002
paths:
  task: /project-os/runtime/tasks/010-floating-window-display/task.md
  reading_pack: /project-os/runtime/tasks/010-floating-window-display/reading-pack.md
  clarification: /project-os/runtime/tasks/010-floating-window-display/clarification.md
  plan: /project-os/runtime/tasks/010-floating-window-display/plan.md
  implementation: /project-os/runtime/tasks/010-floating-window-display/implementation.md
  review: /project-os/runtime/tasks/010-floating-window-display/review.md
  validation: /project-os/runtime/tasks/010-floating-window-display/validation.md
  knowledge_sync: /project-os/runtime/tasks/010-floating-window-display/knowledge-sync.md
  closure: /project-os/runtime/tasks/010-floating-window-display/closure.md
artifacts:
  reading_pack: /project-os/runtime/tasks/010-floating-window-display/reading-pack.md
gates:
  context_scanned: false
  user_confirmed: false
  plan_ready: false
  review_passed: false
  validation_passed: false
  knowledge_synced: false
required_reads:
  - id: root-index
    path: /project-os/INDEX.md
    reason: 先建立 Project OS 根结构
  - id: core-index
    path: /project-os/core/INDEX.md
    reason: 理解通用规范与约束
  - id: runtime-index
    path: /project-os/runtime/INDEX.md
    reason: 理解运行时域职责
  - id: runtime-workflow-index
    path: /project-os/runtime/workflow/INDEX.md
    reason: 理解状态机入口
  - id: runtime-contract
    path: /project-os/runtime/workflow/runtime-contract.md
    reason: 理解运行时字段和门禁
  - id: runtime-state-machine
    path: /project-os/runtime/workflow/state-machine-rules.md
    reason: 理解主流转和回退规则
  - id: knowledge-base-index
    path: /project-os/knowledge-base/INDEX.md
    reason: 进入项目知识库
  - id: project-overview
    path: /project-os/knowledge-base/project/overview.md
    reason: 了解项目背景
  - id: project-current-status
    path: /project-os/knowledge-base/project/current-status.md
    reason: 了解项目当前状态
  - id: architecture-index
    path: /project-os/knowledge-base/architecture/INDEX.md
    reason: 了解项目架构入口
  - id: module-map
    path: /project-os/knowledge-base/architecture/module-map.md
    reason: 理解能力边界
  - id: knowledge-feature-1
    path: /project-os/knowledge-base/features/001-floating-watchlist-mvp/INDEX.md
    reason: 理解 001 相关稳定知识
  - id: component-COMP-CORE-002
    path: /project-os/knowledge-base/components/COMP-CORE-002-glass-container-widget.md
    reason: 确认组件 COMP-CORE-002 的使用约束
conditional_reads:
  - id: context-decision-log
    events:
      - context_scanned
    docs:
      - path: /project-os/knowledge-base/architecture/decision-log.md
        reason: 检查历史决策是否冲突
  - id: task-review-rules
    events:
      - task_review
    docs:
      - path: /project-os/core/architecture-principles.md
        reason: review 时检查架构符合性
      - path: /project-os/core/engineering-rules.md
        reason: review 时检查实现约束
  - id: task-validation-rules
    events:
      - task_validation
    docs:
      - path: /project-os/core/testing-rules.md
        reason: 验证前检查测试规范
      - path: /project-os/core/validation-evidence-rules.md
        reason: 验证前检查证据要求
  - id: knowledge-sync-rules
    events:
      - knowledge_sync
    docs:
      - path: /project-os/core/knowledge-protocol.md
        reason: 同步前确认知识库边界
      - path: /project-os/knowledge-base/INDEX.md
        reason: 选择合适的知识沉淀位置
last_updated: 2026-04-30
```
<!-- PROJECT_OS:CARD:END -->

## 03. 用户目标

完成悬浮窗显示能力的新增任务，让悬浮容器可以稳定显示、适配桌面优先场景，并保持与既有悬浮首页能力一致。

## 04. 当前理解

- 本次任务目标模块：floating_overlay / platform_bridge
- 关联知识 Feature：1
- 关联组件：COMP-CORE-002
- 本次目标是新增悬浮窗显示能力入口，并确保知识回写链路可闭合
- 当前默认动作：先扫描知识库并生成 Reading Pack

## 05. 阻塞与决策

- 当前阻塞：无
- 若在阅读后发现悬浮窗交互边界或平台约束不明确，进入 `clarifying`
