# 阅读协议

- 文档类型：约束
- 阅读级别：固定必读
- 更新策略：冻结
- 可修改区域：附录、示例
- 禁止修改：固定必读、条件必读、阻塞升级规则
- 责任角色：Coordinator / Agent
- 最后更新：2026-03-26

## 01. 固定必读

01. `project-os/core/INDEX.md`
02. `project-os/runtime/workflow/INDEX.md`
03. `project-os/runtime/workflow/state-machine-rules.md`
04. `project-os/knowledge-base/INDEX.md`

## 02. 条件必读

- 命中能力边界：优先读 `knowledge-base/architecture/module-map.md`
- 命中知识 Feature：读对应 `knowledge-base/features/<feature>/INDEX.md`
- 涉及测试：读测试规范和验证证据规范

## 03. 阻塞升级

出现下列情况必须与用户沟通：
- 验收标准不明确
- 方案存在高影响分歧
- 数据源、接口、平台能力无定论
- 知识库存在冲突事实
