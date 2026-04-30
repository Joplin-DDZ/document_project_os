# 008 Plan - 自然渐变背景改造

- 文档类型：实施计划
- 阅读级别：固定必读
- 更新策略：受控更新
- 责任角色：Builder
- 最后更新：2026-04-01

## 01. 计划概述

将 Flutter 应用背景从简单双色渐变改造为自然三色渐变（天空蓝、日落橙、薰衣草紫），同时保持与现有毛玻璃容器组件的兼容性。

## 02. 修改范围

### 修改文件
- `stock/lib/core/config/app_theme.dart` - 更新渐变颜色和颜色常量

### 无架构变更
- GlassContainer 组件已正确实现
- 渐变通过 `AppTheme.gradientBackground` 访问器使用
- 单一变更点

## 03. 颜色方案

### 推荐方案：垂直黄昏渐变 (Scheme A)
```
顶部 → 天空蓝 (#87CEEB)
中部 → 薰衣草紫 (#E6E6FA)
底部 → 日落橙 (#FFA07A)
```
- 方向：从上到下垂直
- 感觉：优雅的黄昏过渡

### 备选方案 B：对角黄金时段
```
左上 → 天空蓝 (#87CEEB)
中心 → 薰衣草紫 (#D8BFD8)
右下 → 日落橙 (#FFB07C)
```

### 备选方案 C：水平日出
```
左 → 天空蓝 (#87CEEB)
中 → 薰衣草紫 (#E6E6FA)
右 → 日落橙 (#FFA07A)
```

## 04. 实施步骤

### Phase 1: 颜色常量
1. **更新 AppTheme 颜色常量** (文件: `stock/lib/core/config/app_theme.dart`)
   - 操作：添加自然渐变色常量
   - 新常量：
     - `skyBlue`: Color(0xFF87CEEB)
     - `lavenderPurple`: Color(0xFFE6E6FA)
     - `sunsetOrange`: Color(0xFFFFA07A)
   - 依赖：无
   - 风险：低

### Phase 2: 渐变改造
2. **修改 gradientBackground 访问器** (文件: `stock/lib/core/config/app_theme.dart`)
   - 操作：从双色改为三色 LinearGradient
   - 渐变方向：`Alignment.topCenter` 到 `Alignment.bottomCenter`（垂直）
   - 颜色站：
     - 0.0: skyBlue (#87CEEB)
     - 0.5: lavenderPurple (#E6E6FA)
     - 1.0: sunsetOrange (#FFA07A)
   - 依赖：Phase 1
   - 风险：低

### Phase 3: 验证
3. **运行 Flutter Analyze** (命令: `flutter analyze`)
   - 操作：在 stock/ 目录执行 `flutter analyze`
   - 预期：No issues found
   - 依赖：Phase 1-2
   - 风险：低

## 05. 风险与缓解

| 风险 | 缓解措施 |
|------|----------|
| 毛玻璃容器可能因更丰富的渐变显得太不透明 | GlassContainer 使用 BackdropFilter，会自然采样背景，如需调整可降低玻璃背景 alpha |
| 颜色对比度可能影响文字可读性 | 所有文字都在玻璃容器内，提供一致的背景 |

## 06. 成功标准

- [ ] 颜色常量已添加到 AppTheme
- [ ] gradientBackground 返回三色 LinearGradient
- [ ] Flutter Analyze 通过
- [ ] 毛玻璃容器在新渐变上保持透明

## 07. 下一步

1. 进入 `implementing` 状态
2. 执行 Phase 1-3
3. 使用 tdd-guide agent 进行测试
4. 使用 code-reviewer agent 评审
5. 使用 e2e-runner agent 进行 UI 验证
