# Runtime Task 模板

- 文档类型：运行时任务
- 阅读级别：固定必读
- 更新策略：受控更新
- 责任角色：Coordinator / Builder
- 最后更新：YYYY-MM-DD

## 01. 当前状态

- 当前状态：received

## 02. Runtime Task Card

<!-- PROJECT_OS:CARD:START -->
```yaml
entity: runtime_task
id: "001"
name: 示例运行时任务
slug: sample-runtime-task
source: user
owner: coordinator
targets:
  modules:
    - sample_module
  knowledge_features: []
  components: []
paths:
  task: /project-os/runtime/tasks/001-sample-runtime-task/task.md
  reading_pack: /project-os/runtime/tasks/001-sample-runtime-task/reading-pack.md
  clarification: /project-os/runtime/tasks/001-sample-runtime-task/clarification.md
  plan: /project-os/runtime/tasks/001-sample-runtime-task/plan.md
  implementation: /project-os/runtime/tasks/001-sample-runtime-task/implementation.md
  review: /project-os/runtime/tasks/001-sample-runtime-task/review.md
  validation: /project-os/runtime/tasks/001-sample-runtime-task/validation.md
  knowledge_sync: /project-os/runtime/tasks/001-sample-runtime-task/knowledge-sync.md
  closure: /project-os/runtime/tasks/001-sample-runtime-task/closure.md
artifacts:
  reading_pack: /project-os/runtime/tasks/001-sample-runtime-task/reading-pack.md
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
    reason: 先理解 Project OS 根结构
conditional_reads:
  - id: review-core-rules
    events:
      - task_review
    docs:
      - path: /project-os/core/architecture-principles.md
        reason: review 时检查架构一致性
last_updated: YYYY-MM-DD
```
<!-- PROJECT_OS:CARD:END -->

## 03. 用户目标

用 3 到 5 句写清这次任务由用户下发的目标。

## 04. 当前理解

- 当前准备处理的对象是什么
- 已知约束是什么
- 预计先读取哪些知识

## 05. 阻塞与决策

- 当前是否存在阻塞
- 若存在，需要用户决定什么
