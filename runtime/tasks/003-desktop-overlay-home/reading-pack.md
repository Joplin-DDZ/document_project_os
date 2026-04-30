# 003 Reading Pack

- 文档类型：阅读包
- 阅读级别：参考阅读
- 更新策略：实时更新
- 责任角色：Coordinator / Agent
- 最后更新：2026-03-26

## 01. 生成信息

- 任务 ID：003
- 任务名称：桌面悬浮首页打磨与知识回写
- 触发事件：context_scanned
- 生成时间：2026-03-26 23:32

## 02. 固定必读

| 序号 | 文档 | 原因 |
|------|------|------|
| 01 | `/project-os/INDEX.md` | 先建立 Project OS 根结构 |
| 02 | `/project-os/core/INDEX.md` | 理解通用规范与约束 |
| 03 | `/project-os/core/reading-protocol.md` | 理解阅读顺序 |
| 04 | `/project-os/runtime/INDEX.md` | 理解运行时域职责 |
| 05 | `/project-os/runtime/workflow/INDEX.md` | 理解状态机入口 |
| 06 | `/project-os/runtime/workflow/runtime-contract.md` | 理解运行时字段和门禁 |
| 07 | `/project-os/runtime/workflow/state-machine-rules.md` | 理解主流转和回退规则 |
| 08 | `/project-os/knowledge-base/INDEX.md` | 进入项目知识库 |
| 09 | `/project-os/knowledge-base/project/overview.md` | 了解项目背景 |
| 10 | `/project-os/knowledge-base/project/current-status.md` | 了解项目当前状态 |
| 11 | `/project-os/knowledge-base/architecture/INDEX.md` | 了解项目架构入口 |
| 12 | `/project-os/knowledge-base/architecture/module-map.md` | 理解能力边界 |
| 13 | `/project-os/knowledge-base/features/001-floating-watchlist-mvp/INDEX.md` | 理解 001 相关稳定知识 |
| 14 | `/project-os/knowledge-base/components/COMP-CORE-001-status-badge-widget.md` | 确认组件 COMP-CORE-001 的使用约束 |

## 03. 事件命中文档

| 序号 | 文档 | 原因 |
|------|------|------|
| 01 | `/project-os/knowledge-base/architecture/decision-log.md` | 检查历史决策是否冲突 |

## 04. 目标快照

- 模块：floating_overlay / platform_bridge
- 知识 Feature：001
- 组件：COMP-CORE-001

## 05. 阅读备注

- 先完成固定必读，再按事件继续展开
- 若阅读后仍存在关键不确定项，必须进入 `clarifying`
