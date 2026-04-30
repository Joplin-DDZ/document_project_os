# 文档协议

- 文档类型：约束
- 阅读级别：固定必读
- 更新策略：冻结
- 可修改区域：附录、示例
- 禁止修改：文档分类、Card 协议、元信息字段
- 责任角色：Coordinator / Agent
- 最后更新：2026-03-26

## 01. 文档分域

- `core`：规则文档
- `knowledge-base`：项目知识文档
- `runtime`：运行时任务文档

## 02. 元信息最小集合

每份文档开头必须包含：
- `文档类型`
- `阅读级别`
- `更新策略`
- `责任角色`
- `最后更新`

## 03. Card 规则

必须带 Card 的主文档：
- `project-os/knowledge-base/INDEX.md`
- `project-os/knowledge-base/features/<feature>/INDEX.md`
- `project-os/runtime/tasks/<task>/task.md`
- `project-os/runtime/workflow/runtime-contract.md`

## 04. 状态规则

- 运行时任务状态写在 `task.md` 的 `- 当前状态：...`
- 项目生命周期状态写在 `knowledge-base/INDEX.md` 的 `- 当前状态：...`
- 知识 Feature 不使用运行时状态
- 已废弃字段 `status` 不允许出现在 Project / Knowledge Feature / Runtime Task 的 Card 中

## 05. 排序规则

- 需要稳定排序的列表统一前置序号
- 推荐使用固定宽度：`01`、`02`、`03`
- 排序序号与对象 ID 分离
