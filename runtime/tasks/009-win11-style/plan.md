# 009 Win11风格UI改造 - Implementation Plan

- 文档类型：实施计划
- 阅读级别：必读
- 更新策略：受控更新
- 责任角色：Builder
- 生成时间：2026-04-01
- 更新时间：2026-04-01 (根据实际代码扫描更新)

## 01. Win11 风格标准

### 1.1 圆角系统 (Win11 Fluent Design)

| 组件 | iOS 26 值 | Win11 目标值 |
|------|-----------|--------------|
| GlassContainer borderRadius | 20.0 | **8.0** |
| GlassButton borderRadius | 12.0 | **8.0** |
| CardTheme borderRadius | 20 | **8** |
| ElevatedButton borderRadius | 12 | **8** |
| OutlinedButton borderRadius | 12 | **8** |
| InputDecoration borderRadius | 12 | **8** |

### 1.2 毛玻璃参数 (Win11 Acrylic)

| 参数 | iOS 26 值 | Win11 建议值 |
|------|-----------|--------------|
| blurSigma | 10.0 | 8.0 |
| 背景透明度 | 0.15 (15%) | 0.12 (12%) |
| 边框透明度 | 0.20 (20%) | 0.15 (15%) |

### 1.3 Win11 设计特征

- **Mica / Acrylic 效果**：轻度模糊，半透明背景
- **Subtle borders**：1px 白色边框，低透明度
- **Flat shadows**：柔和阴影，不过度强调深度
- **8px 圆角**：Win11 Fluent Design 标准

## 02. 修改范围

### 2.1 核心文件

| 文件 | 修改内容 | 状态 |
|------|----------|------|
| `stock/lib/core/config/app_theme.dart` | CardTheme borderRadius: 20→8, 所有按钮 borderRadius: 12→8 | **待修改** |
| `stock/lib/features/floating_overlay/presentation/pages/overlay_home_page.dart` | 2处 borderRadius: 20.0→8.0 | **待修改** |
| `stock/lib/features/floating_overlay/presentation/widgets/quote_tile_widget.dart` | 1处 borderRadius: 20.0→8.0 | **待修改** |

### 2.2 已确认无需修改

| 文件 | 原因 |
|------|------|
| `glass_container.dart` | 默认 borderRadius 已为 **8.0**，无需修改 |
| `status_badge_widget.dart` | 使用全圆角 `BorderRadius.circular(999)`，保持不变 |

### 2.3 组件参数变更

```dart
// AppTheme 变更 (app_theme.dart)
cardTheme borderRadius: 20 → 8
elevatedButton borderRadius: 12 → 8
outlinedButton borderRadius: 12 → 8
inputDecoration borderRadius: 12 → 8

// Overlay 页面变更 (overlay_home_page.dart)
borderRadius: 20.0 → 8.0 (2处)

// QuoteTile 组件变更 (quote_tile_widget.dart)
borderRadius: 20.0 → 8.0 (1处)
```

## 03. 实施步骤

### 步骤 1：更新 AppTheme 全局圆角

- 文件: `stock/lib/core/config/app_theme.dart`
- 修改项:
  - `CardThemeData` borderRadius: 20 → 8
  - `elevatedButtonTheme` borderRadius: 12 → 8
  - `outlinedButtonTheme` borderRadius: 12 → 8
  - `inputDecorationTheme` borderRadius: 12 → 8
- 更新类注释为 Win11 风格

### 步骤 2：更新 FloatingOverlay 模块显式圆角

- 文件:
  - `overlay_home_page.dart` (第43行, 第44行)
  - `quote_tile_widget.dart` (第23行)
- 修改: 所有 `borderRadius: 20.0` → `borderRadius: 8.0`

### 步骤 3：全局验证

- 运行 `flutter analyze`
- 全局搜索确认无 `borderRadius: 20` 遗漏
- 检查全局圆角一致性

### 步骤 4：知识库同步 (可选)

- 更新 `COMP-CORE-002-glass-container-widget.md` 中的 Win11 参数说明

## 04. 验证计划

### 4.1 代码验证

| 验证项 | 标准 | 工具 |
|--------|------|------|
| Flutter Analyze | 无 error | `flutter analyze` |
| 圆角一致性 | 全局无 borderRadius = 20 | `grep -r "borderRadius.*20"` |
| 主题覆盖 | CardTheme, ButtonTheme, InputDecorationTheme 均为 8px | 代码审查 |

### 4.2 视觉验证 (E2E)

- 启动应用检查毛玻璃效果
- 确认 8px 圆角正确渲染
- 验证全局视觉一致性

## 05. 风险与注意事项

| 风险 | 影响 | 缓解措施 |
|------|------|----------|
| 其他模块硬编码圆角 | 样式不一致 | 全局搜索确认 |
| 知识库文档未同步 | 后续开发困惑 | 修改后同步更新 |

## 06. 交付物

| 交付物 | 状态 |
|--------|------|
| app_theme.dart 更新 | 待实施 |
| overlay_home_page.dart 更新 | 待实施 |
| quote_tile_widget.dart 更新 | 待实施 |
| Flutter Analyze 通过 | 待验证 |
