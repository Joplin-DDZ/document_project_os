# COMP-CORE-002 Glass Container Widget

- 文档类型：组件
- 阅读级别：条件必读
- 更新策略：受控更新
- 责任角色：Knowledge Agent
- 最后更新：2026-03-28

## 01. 组件定位

iOS 26 Liquid Glass 风格毛玻璃容器组件，提供可复用的毛玻璃效果实现。

## 02. 代码路径

- `stock/lib/core/shared_widgets/glass_container.dart`

## 03. 设计规范

### 毛玻璃效果
- 使用 `BackdropFilter` + `ImageFilter.blur`
- sigmaX/Y: 8-10 实现轻度模糊
- 背景色透明度 0.1-0.2

### 圆角系统
- 卡片圆角：20px
- 按钮圆角：12px

### 边框
- 1px 白色 20% 透明度

### 阴影
- 黑色 10% 透明度
- blurRadius: 20
- offset: (0, 10)

## 04. 组件 Variants

### GlassContainer
通用毛玻璃容器，支持自定义圆角、模糊度、背景色。

### GlassButton
毛玻璃风格按钮，适用于 iOS 26 风格交互。
