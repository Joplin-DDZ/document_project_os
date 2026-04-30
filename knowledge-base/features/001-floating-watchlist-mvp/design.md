# 悬浮自选股监控设计要点

- 文档类型：知识 Feature
- 阅读级别：条件必读
- 更新策略：受控更新
- 责任角色：Knowledge Agent / Architect
- 最后更新：2026-03-28

## 01. 设计要点

- `watchlist` 提供被监控标的集合
- `market_data` 负责快照获取与解析
- `floating_overlay` 负责展示聚合后的报价视图
- 共享状态展示通过 `status_badge_widget` 承接

## 02. iOS 26 Liquid Glass 风格

### 设计规范
- 毛玻璃效果：使用 `BackdropFilter` + `ImageFilter.blur`
- 圆角：卡片 20px，按钮 12px，徽章胶囊形
- 渐变背景：从 #F4F7F5 到 #E8F0F0 对角线渐变
- 阴影：黑色 8-10% 透明度，blurRadius 20

### 相关组件
- COMP-CORE-001: StatusBadgeWidget（毛玻璃风格徽章）
- COMP-CORE-002: GlassContainer（毛玻璃容器）
