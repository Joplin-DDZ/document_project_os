# 007 Plan

- 文档类型：运行时计划
- 阅读级别：参考阅读
- 更新策略：实时更新
- 责任角色：Coordinator / Builder
- 最后更新：2026-04-01

## 01. 实现计划

将 Flutter 项目 UI 统一改造为半透明玻璃风格，复用已有的 `GlassContainer` 组件，消除代码重复。

## 02. 阶段划分

### Phase 1: 重构 QuoteTileWidget
- 修改 `stock/lib/features/floating_overlay/presentation/widgets/quote_tile_widget.dart`
- 用 `GlassContainer` 替代直接使用 `BackdropFilter`
- 统一圆角、模糊度、边框样式

### Phase 2: 重构 OverlayHomePage
- 修改 `stock/lib/features/floating_overlay/presentation/pages/overlay_home_page.dart`
- 标题区改用 `GlassContainer`
- 保持渐变背景和整体布局

### Phase 3: 验证与检查
- 运行 `flutter analyze` 确保无错误
- 检查组件复用情况

## 03. 依赖项

- GlassContainer 组件（已存在）
- AppTheme 主题配置（已存在）

## 04. 风险识别

- 低风险：仅涉及 UI 重构，不改变业务逻辑
- 需确保毛玻璃效果在所有平台上表现一致
