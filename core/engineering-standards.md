# Flutter 工程标准

- 文档类型：标准
- 阅读级别：固定必读
- 更新策略：冻结
- 可修改区域：附录、示例
- 禁止修改：核心工程标准
- 责任角色：Builder / Reviewer / Agent
- 最后更新：2026-03-31

## 01. 代码规范

### 1.1 命名规范

| 类型 | 规范 | 示例 |
|------|------|------|
| Dart 文件 | snake_case | `glass_container.dart` |
| 类名 | PascalCase | `class GlassContainer extends StatelessWidget` |
| 变量/函数 | camelCase | `final buildContext = ...;` |
| 常量 | camelCase（全局），PascalCase（枚举值） | `const maxRetries = 3;` |
| 私有成员 | `_camelCase` | `int _counter = 0;` |
| 状态管理 | `$NameState` | `_HomePageState extends State<HomePage>` |

### 1.2 长度限制

| 限制项 | 最大值 | 测量方式 |
|--------|--------|----------|
| 函数长度 | 50行 | 非空非注释行 |
| 文件长度 | 800行 | 总行数 |
| 嵌套深度 | 4层 | if/for/while/switch/try 嵌套 |
| 参数数量 | 5个 | 函数签名参数 |

### 1.3 Immutability（不可变性）

**核心原则**：创建新对象，不修改原对象

```dart
// ❌ 错误：修改原对象
void addItem(List<String> items, String item) {
  items.add(item);  // 突变
}

// ✅ 正确：返回新对象
List<String> addItem(List<String> items, String item) {
  return [...items, item];  // 扩展
}
```

**适用场景**：
- 状态管理（StateNotifier/ChangeNotifier）
- 数据模型（Model）
- 列表/集合操作
- 配置对象

**例外**：在 `StatefulWidget` 的 `State` 类内部可以使用可变字段。

### 1.4 错误处理

```dart
// ✅ 所有async操作必须有try-catch
Future<void> fetchData() async {
  try {
    final result = await api.fetch();
    // 处理结果
  } catch (e, stackTrace) {
    // 记录错误
    // 恢复或向上抛出
    rethrow;
  }
}

// ✅ 公共API必须有输入验证
void processOrder(Order order) {
  if (order == null) {
    throw ArgumentError.notNull('order');
  }
  if (order.id == null) {
    throw ArgumentError('order.id cannot be null');
  }
  // 处理逻辑
}
```

### 1.5 硬编码禁止

| 类型 | 禁止 | 正确做法 |
|------|------|----------|
| 字符串 | `"Submit"`, `"Loading..."` | i18n 或常量 |
| 数字 | `120`, `5000` | `const timeout = Duration(seconds: 5);` |
| URL | `"https://api.example.com"` | 环境配置 |
| 颜色 | `Color(0xFF123456)` | 主题常量 |
| 路径 | `"/data/users"` | Platform-specific配置 |

### 1.6 导入规范

```dart
// ✅ 正确顺序
import 'dart:io';                   // Dart SDK
import 'package:flutter/material.dart'; // Package
import 'package:provider/provider.dart'; // Package
import 'package:stock/core/config/theme.dart'; // 项目内部 package
import '../models/user.dart';         // 相对路径
import '../../utils/extensions.dart';  // 相对路径
```

**层依赖规则**（必须遵守）：
- Domain 层**禁止**导入 Presentation 层
- Application 层**禁止**导入 Presentation 层
- 跨模块依赖必须通过公共 API

## 02. 注释规范

### 2.1 必须注释

| 位置 | 要求 | 示例 |
|------|------|------|
| 公共API | 所有export的类型和函数 | `/// 发送验证码到指定手机号` |
| 复杂逻辑 | 超过5行的业务逻辑 | `// 处理分页逻辑：当前页*每页大小` |
| 非显而易见的代码 | 任何需要"为什么这样写"的代码 | `// 乘以2是因为后端返回的是半分值` |
| TODO | 未完成的工作 | `// TODO(flagbreach): 7天后移除临时方案` |
| Bug修复 | 临时绕过 | `// BUGFIX(1234): 临时修复，7天后回滚` |

### 2.2 注释风格

```dart
/// 这是一个简洁的单行文档注释，用于描述公共API。
///
/// 可以使用多行来描述更复杂的函数：
/// - 参数含义
/// - 返回值
/// - 抛出的异常
/// - 使用示例
///
/// ```dart
/// final result = await service.doSomething();
/// ```
Future<Result> doSomething();

/// 内部实现注释（使用//而非///）
// 这里是实现细节，不需要对外文档化
```

### 2.3 禁止注释

- 解释显而易见的事情：`i++; // i自增` ❌
- 注释掉的代码（使用TODO代替）❌
- 过时的信息 ❌
- 与代码矛盾的注释 ❌

## 03. 性能要求

### 3.1 性能红线

| 指标 | 阈值 | 测量方式 |
|------|------|----------|
| 首屏加载 | < 2秒 | Flutter DevTools |
| 列表滚动 | 60 FPS | Flutter DevTools |
| API响应 | < 500ms | 日志记录 |
| 内存占用 | < 200MB | DevTools Memory |

### 3.2 优化建议

```dart
// ✅ 使用 const 构造函数
const Card(
  child: Text('Hello'),
);

// ✅ 列表使用 keys
ListView.builder(
  itemCount: items.length,
  itemBuilder: (_, index) => MyItem(key: ValueKey(items[index].id)),
);

// ✅ 延迟加载（不在build中执行耗时操作）
@override
Widget build(BuildContext context) {
  // 快速同步操作
  return FutureBuilder(
    future: _loadData(),  // 在initState中启动
    builder: (context, snapshot) {
      // 构建UI
    },
  );
}

// ✅ 使用 RepaintBoundary 隔离重绘
RepaintBoundary(
  child: ExpensiveWidget(),
);
```

### 3.3 禁止的模式

```dart
// ❌ 在build中创建新对象
@override
Widget build(BuildContext context) {
  final items = List.generate(100, (i) => Item(i)); // 每次build都创建
}

// ✅ 在initState或类字段中创建
class _MyWidgetState extends State<MyWidget> {
  final items = List.generate(100, (i) => Item(i)); // 只创建一次
}

// ❌ 无必要的setState
setState(() {
  _counter++;  // 实际上没有改变UI
});
```

## 04. 安全要求

### 4.1 输入验证

| 来源 | 必须验证 |
|------|----------|
| 用户输入 | 非空、类型、范围、格式 |
| API响应 | 非空、类型、范围、安全性 |
| 文件内容 | 格式、大小、编码 |
| URL参数 | 格式、协议、白名单 |

```dart
// ✅ 所有公共API必须验证输入
void validateEmail(String? email) {
  if (email == null || email.isEmpty) {
    throw ArgumentError('email cannot be empty');
  }
  if (!RegExp(r'^[\w-\.]+@([\w-]+\.)+[\w-]{2,4}$').hasMatch(email)) {
    throw ArgumentError('email format is invalid');
  }
}

// ✅ 验证API响应
Future<User> fetchUser(String id) async {
  final response = await api.get('/users/$id');
  if (response.data == null) {
    throw StateError('User not found');
  }
  return User.fromJson(response.data);
}
```

### 4.2 敏感数据

| 类型 | 要求 |
|------|------|
| 密码 | 不存储、不打印、即时清除 |
| Token | 内存存储、不持久化、过期处理 |
| 用户信息 | 最小化原则、隐私保护 |
| 日志 | 不记录敏感信息 |

```dart
// ❌ 禁止在日志中记录敏感信息
logger.d('User login: $password'); // 禁止

// ✅ 脱敏日志
logger.d('User login: ${user.email}'); // 只记录非敏感信息
```

### 4.3 错误消息

| 要求 | 说明 |
|------|------|
| 对用户 | 友好提示，不泄露技术细节 |
| 对日志 | 详细上下文，方便调试 |
| 禁止 | 不在用户界面显示堆栈跟踪 |

```dart
// ✅ 对外友好，对内详细
try {
  await processOrder(order);
} catch (e, stack) {
  logger.e('Order processing failed', error: e, stackTrace: stack);
  // 对用户显示友好消息
  showSnackBar('订单处理失败，请稍后重试');
}
```

## 05. 测试要求

### 5.1 覆盖率要求

| 类型 | 最低覆盖率 | 测量命令 |
|------|------------|----------|
| 单元测试 | >= 80% | `flutter test --coverage` |
| Widget测试 | 关键组件 | `flutter test` |
| 集成测试 | 关键流程 | 手动/自动化 |

### 5.2 测试分层

```dart
// ✅ 单元测试：纯函数、Repository、UseCase
group('GlassContainer', () {
  test('should apply blur effect', () {
    final container = GlassContainer(
      blur: 10,
      opacity: 0.5,
    );
    expect(container.blur, 10);
  });
});

// ✅ Widget测试：独立组件
testWidgets('should render status badge', (tester) async {
  await tester.pumpWidget(
    MaterialApp(home: StatusBadge(status: 'up')),
  );
  expect(find.text('UP'), findsOneWidget);
});

// ✅ 集成测试：完整流程
testWidgets('should complete order flow', (tester) async {
  // 启动应用
  // 执行操作
  // 验证结果
});
```

### 5.3 测试命名

```dart
test('ClassName_method_condition_expectedBehavior', () {
  // Arrange
  final calculator = OrderCalculator();

  // Act
  final result = calculator.calculateDiscount(
    price: 100,
    discount: 0.2,
  );

  // Assert
  expect(result, 80);
});
```

## 06. Review要求

### 6.1 Review检查清单

#### 架构符合性（4项）
- [ ] 目录结构正确
- [ ] 层依赖无逆向
- [ ] 模块边界清晰
- [ ] 公共API有文档

#### 逻辑合理性（4项）
- [ ] 业务逻辑位置正确
- [ ] 错误处理完善
- [ ] 状态管理规范
- [ ] 无硬编码值

#### 代码质量（5项）
- [ ] 命名规范
- [ ] 无硬编码字符串
- [ ] 函数长度 < 50行
- [ ] 文件长度 < 800行
- [ ] 嵌套深度 < 4层

### 6.2 问题优先级

| 优先级 | 定义 | 处理方式 |
|--------|------|----------|
| Critical | 运行时崩溃、数据丢失、安全漏洞 | 必须修复 |
| High | 功能不正确、严重性能问题 | 必须修复 |
| Medium | 代码不规范、可优化 | 建议修复 |
| Low | 代码风格偏好 | 可选修复 |

### 6.3 Review结论

| 结论 | 条件 |
|------|------|
| **通过** | 所有Critical/High问题已修复，Medium问题有明确理由 |
| **不通过** | 存在未解决的Critical/High问题 |

详见：`core/review-criteria.md`

## 07. Validation要求

### 7.1 Validation检查清单

#### 构建验证（3项）
- [ ] Flutter Analyze 0 errors
- [ ] iOS构建成功
- [ ] Android构建成功

#### 测试验证（2项）
- [ ] 单元测试覆盖率 >= 80%
- [ ] Widget测试关键组件通过

#### 功能验证（2项）
- [ ] 计划步骤完成
- [ ] 无回归

### 7.2 证据要求

| 类型 | 必须包含 |
|------|----------|
| 命令 | 完整执行命令 |
| 环境 | OS、Flutter版本、Dart版本 |
| 输出 | 命令的实际输出摘要 |
| 时间戳 | 执行时间 |

详见：`core/validation-criteria.md`

## 08. 相关文档

| 文档 | 路径 | 用途 |
|------|------|------|
| 架构原则 | core/architecture-principles.md | 架构决策 |
| Flutter分层 | core/flutter-structure.md | 分层规范 |
| Review标准 | core/review-criteria.md | 审查检查项 |
| Validation标准 | core/validation-criteria.md | 验证检查项 |
| 安全规则 | core/security-rules.md | 安全约束 |
| 测试规则 | core/testing-rules.md | 测试约束 |
