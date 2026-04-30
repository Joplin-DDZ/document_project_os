# 知识 Feature 索引模板

- 文档类型：知识 Feature 索引
- 阅读级别：条件必读
- 更新策略：受控更新
- 责任角色：Knowledge Agent
- 最后更新：YYYY-MM-DD

## 01. Feature Card

<!-- PROJECT_OS:CARD:START -->
```yaml
entity: knowledge_feature
id: FEAT-XXX
name: 示例知识 Feature
slug: sample-feature
owner: coordinator
modules:
  - sample_module
components: []
related_runtime_tasks: []
paths:
  index: /project-os/knowledge-base/features/FEAT-XXX-sample-feature/INDEX.md
  overview: /project-os/knowledge-base/features/FEAT-XXX-sample-feature/overview.md
  design: /project-os/knowledge-base/features/FEAT-XXX-sample-feature/design.md
  constraints: /project-os/knowledge-base/features/FEAT-XXX-sample-feature/constraints.md
  change_log: /project-os/knowledge-base/features/FEAT-XXX-sample-feature/change-log.md
last_updated: YYYY-MM-DD
```
<!-- PROJECT_OS:CARD:END -->

## 02. 能力概述

- 用 3 到 5 句描述这个知识 Feature 的稳定能力范围

## 03. 向下入口

01. `overview.md`
02. `design.md`
03. `constraints.md`
04. `change-log.md`

## 04. 强关联导航

- 关联架构：`../../architecture/module-map.md`
- 关联组件：
- 关联运行时任务：
