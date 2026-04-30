# Flutter 目录建议

- 文档类型：约束
- 阅读级别：条件必读
- 更新策略：冻结
- 可修改区域：附录、示例
- 禁止修改：分层定义
- 责任角色：Coordinator / Builder
- 最后更新：2026-03-26

## 01. 推荐目录

```text
project/lib/
  bootstrap/
  core/
    config/
    platform/
    shared_widgets/
  features/
    name1/
    name2/
```

## 02. 新能力落位规则

- 新业务能力进入 `stock/lib/features/<name>/`
- 新平台适配进入 `stock/lib/core/platform/`
- 新共享 UI 进入 `stock/lib/core/shared_widgets/`

## 03. 工程标准

所有代码实现必须遵守 `core/engineering-standards.md` 中的规范，包括：
- 代码规范（命名、长度、Immutability、错误处理）
- 注释规范（必须注释、禁止注释）
- 性能要求（性能红线、优化建议）
- 安全要求（输入验证、敏感数据）
- 测试要求（覆盖率、测试分层）
