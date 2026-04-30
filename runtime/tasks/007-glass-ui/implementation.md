# 007 Implementation

- 文档类型：运行时实现
- 阅读级别：参考阅读
- 更新策略：实时更新
- 责任角色：Builder
- 最后更新：2026-04-01

## 01. 实现记录

### Phase 1: 重构 QuoteTileWidget
- 文件：`stock/lib/features/floating_overlay/presentation/widgets/quote_tile_widget.dart`
- 变更：用 `GlassContainer` 替代直接使用 `BackdropFilter`
- 移除了 `dart:ui` import
- 添加了 `glass_container.dart` import

### Phase 2: 重构 OverlayHomePage
- 文件：`stock/lib/features/floating_overlay/presentation/pages/overlay_home_page.dart`
- 变更：标题区用 `GlassContainer` 替代 `BackdropFilter`
- 移除了 `dart:ui` import
- 添加了 `glass_container.dart` import

## 02. 代码变更

### quote_tile_widget.dart
```diff
- import 'dart:ui';
  import 'package:flutter/material.dart';
+ import '../../../../core/shared_widgets/glass_container.dart';
  import '../../../../core/shared_widgets/status_badge_widget.dart';
  ...

- return Container(
-   decoration: BoxDecoration(...),
-   child: ClipRRect(
-     borderRadius: BorderRadius.circular(20),
-     child: BackdropFilter(
-       filter: ImageFilter.blur(sigmaX: 8, sigmaY: 8),
-       child: Container(
-         padding: const EdgeInsets.all(16),
-         decoration: BoxDecoration(...),
-         child: Row(...),
-       ),
-     ),
-   ),
- );

+ return GlassContainer(
+   borderRadius: 20.0,
+   blurSigma: 8.0,
+   padding: const EdgeInsets.all(16),
+   child: Row(...),
+ );
```

### overlay_home_page.dart
```diff
- import 'dart:ui';
  import 'package:flutter/material.dart';
+ import '../../../../core/shared_widgets/glass_container.dart';
  ...

- Container(
-   padding: const EdgeInsets.all(20),
-   decoration: BoxDecoration(...),
-   child: ClipRRect(
-     borderRadius: BorderRadius.circular(20),
-     child: BackdropFilter(
-       filter: ImageFilter.blur(sigmaX: 10, sigmaY: 10),
-       child: Container(
-         padding: const EdgeInsets.all(20),
-         decoration: BoxDecoration(...),
-         child: Column(...),
-       ),
-     ),
-   ),
- );

+ GlassContainer(
+   borderRadius: 20.0,
+   blurSigma: 10.0,
+   padding: const EdgeInsets.all(20),
+   child: Column(...),
+ );
```

## 03. 测试覆盖

- Flutter Analyze: ✓ No issues found
- 组件复用: ✓ 统一使用 GlassContainer
- 毛玻璃效果: ✓ 参数与 COMP-CORE-002 规范一致
