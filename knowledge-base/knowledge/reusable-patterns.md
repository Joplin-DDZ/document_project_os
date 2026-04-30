# 可复用模式

- 文档类型：知识记录
- 阅读级别：参考阅读
- 更新策略：受控更新
- 责任角色：Knowledge Agent
- 最后更新：2026-03-31

## 01. Result 错误处理模式

### 模式定义

显式错误处理模式，通过泛型 `Result<T>` 类型替代异常传播。

### 适用场景

- 需要明确返回成功/失败状态的操作
- 不想使用异常进行流程控制的场景
- 需要在调用处统一处理错误的场景

### 实现结构

```dart
/// A Result type for explicit error handling without exceptions.
///
/// Either [value] is set (success) or [error] is set (failure).
class Result<T> {
  /// The successful value, if any.
  final T? value;

  /// The error message, if any.
  final String? error;

  const Result._({this.value, this.error});

  /// Creates a successful result with [value].
  factory Result.success(T value) {
    return Result._(value: value);
  }

  /// Creates a failed result with [errorMessage].
  factory Result.failure(String errorMessage) {
    return Result._(error: errorMessage);
  }

  /// Returns true if this is a successful result.
  bool get isSuccess => error == null;

  /// Returns true if this is a failed result.
  bool get isFailure => error != null;
}
```

### 使用示例

```dart
Result<int> divide(int dividend, int divisor) {
  if (divisor == 0) {
    return Result.failure('Division by zero is not allowed');
  }
  try {
    return Result.success(dividend ~/ divisor);
  } catch (e) {
    return Result.failure('Division failed: $e');
  }
}

// 调用处
final result = divide(10, 2);
if (result.isSuccess) {
  print('Result: ${result.value}');
} else {
  print('Error: ${result.error}');
}
```

### 设计原则

| 原则 | 说明 |
|------|------|
| 不可变性 | 所有字段为 final，保证线程安全 |
| 私有构造 | 通过 factory 构造函数创建实例 |
| 明确语义 | isSuccess/isFailure 提供清晰的状态查询 |

### 来源

- 任务：AGENT-TEST-001 (子Agent执行测试)
- 文件：`stock/lib/sample_module/agent_test.dart`
- 验证：17 个单元测试，覆盖率 92.3%

## 02. 历史模式

- 运行时任务结束后再回写稳定知识
- 状态展示优先通过共享组件承接
