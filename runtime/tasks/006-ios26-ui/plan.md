# 006 Plan

- 文档类型：运行时计划
- 阅读级别：参考阅读
- 更新策略：实时更新
- 责任角色：Coordinator / Builder
- 最后更新：2026-03-28

## 01. 任务目标

将现有Flutter项目的UI改造为iOS 26风格，采用类似Liquid Glass的毛玻璃效果、圆角设计、渐变色彩和现代交互。

## 02. 上下文依据

- iOS 26 引入 Liquid Glass 设计语言：毛玻璃效果、透明度、渐变、柔和阴影
- Flutter 可通过 `BackdropFilter` + `ImageFilter.blur` 实现类似效果
- 当前项目使用 Material Design 3，需要改造为更现代的视觉风格

## 03. 实施步骤

| 序号 | 步骤 | 输出 | 风险 |
|------|------|------|------|
| 01 | 创建 glass_container.dart 毛玻璃容器组件 | stock/lib/core/shared_widgets/glass_container.dart | 低 - 纯新增 |
| 02 | 改造 AppTheme 为 iOS 26 风格（渐变背景、圆角） | stock/lib/core/config/app_theme.dart | 低 - 修改现有文件 |
| 03 | 改造 StatusBadgeWidget 为玻璃风格徽章 | stock/lib/core/shared_widgets/status_badge_widget.dart | 低 - 修改现有组件 |
| 04 | 改造 QuoteTileWidget 为玻璃卡片风格 | stock/lib/features/floating_overlay/presentation/widgets/quote_tile_widget.dart | 低 - 修改现有组件 |
| 05 | 改造 OverlayHomePage 背景和布局 | stock/lib/features/floating_overlay/presentation/pages/overlay_home_page.dart | 低 - 修改现有页面 |

## 04. iOS 26 Liquid Glass 设计规范

### 4.1 毛玻璃容器
- 使用 `BackdropFilter` + `ImageFilter.blur(sigmaX: 10, sigmaY: 10)`
- 背景色透明度 0.1-0.2
- 圆角 20-28
- 边框 1px 白色透明度 0.2

### 4.2 色彩系统
- 主色：深青绿 #0C5C56
- 背景渐变：#F4F7F5 -> #E8F0F0
- 玻璃高光：白色透明度 0.15
- 阴影：黑色透明度 0.1

### 4.3 组件规范
- 卡片圆角：20
- 按钮圆角：12
- 徽章圆角：999 (胶囊形)
- 内边距：16-20

## 05. 验证方式

1. **Flutter Analyze**: `flutter analyze` 无 error
2. **构建测试**: `flutter build ios --simulator --no-codesign` 成功
3. **视觉检查**: 确认毛玻璃效果、圆角、渐变正确显示

## 06. 进入实现条件

- [x] Plan 文档完成
- [x] iOS 26 设计规范明确
- [ ] Task Card 已更新 gates.plan_ready=true
