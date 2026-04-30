# 脚本参考

- 文档类型：项目
- 阅读级别：参考阅读
- 更新策略：受控更新
- 可修改区域：说明、示例
- 禁止修改：标题结构
- 责任角色：Coordinator / Agent
- 最后更新：2026-03-28

## 00. 执行规范

### 路径规则

**所有脚本必须使用绝对路径执行。**

原因：Agent 执行脚本时工作目录可能不确定（如 `cd stock && flutter analyze` 后工作目录变为 `stock/`），使用绝对路径可避免相对路径解析错误。

```bash
# 正确：使用绝对路径
python D:/DevProject/CodeX/harness_-flutter/project-os/core/scripts/transition_state.py \
  --task-dir D:/DevProject/CodeX/harness_-flutter/project-os/runtime/tasks/006-ios26-ui \
  --to reviewing

# 错误：使用相对路径（依赖当前工作目录）
cd stock && flutter analyze  # 执行后工作目录改变
python project-os/core/scripts/transition_state.py  # 此时 project-os 路径已变化
```

### 工作目录管理

- 执行脚本前确认当前工作目录
- 脚本内部会调用 `repo_root_from()` 获取仓库根目录
- 避免在脚本执行前执行 `cd` 命令改变工作目录

## 01. create_feature.py

用途：创建知识库中的知识 Feature。

输入：
- `--id`
- `--name`
- `--module`
- `--component` 可选
- `--slug` 可选

输出：
- `knowledge-base/features/<feature>/INDEX.md`
- `overview.md`
- `design.md`
- `constraints.md`
- `change-log.md`

## 02. create_task.py

用途：根据用户任务目标创建运行时任务实例。

输入：
- `--id`
- `--name`
- `--goal`
- `--module`
- `--feature` 可选
- `--component` 可选
- `--slug` 可选

输出：
- `runtime/tasks/<task>/task.md`
- `reading-pack.md`
- `clarification.md`
- `plan.md`
- `implementation.md`
- `review.md`
- `validation.md`
- `knowledge-sync.md`
- `closure.md`

## 03. build_reading_pack.py

用途：基于运行时任务 Card 的 `required_reads` 和 `conditional_reads` 重新生成 Reading Pack。

常用参数：
- `--task-dir`
- `--event`，可重复传入

## 04. transition_state.py

用途：按状态机推进运行时任务状态。

常用参数：
- `--task-dir`
- `--to`
- `--set-gate key=true|false`
- `--reason`，用于 `blocked / paused / cancelled`

说明：
- 真实状态写在 `task.md` 的状态行
- 状态变更会自动触发索引刷新和全量校验
- 如果后续校验失败，脚本会回滚这次变更

## 05. sync_indexes.py

用途：刷新 `knowledge-base` 和 `runtime` 的关键索引，以及项目卡片中的活跃任务列表。

## 06. validate_docs.py

用途：校验整个 Project OS。

当前校验范围：
- 元信息完整性
- Card 字段与禁用字段
- 运行时状态合法性
- 门禁与关键结论字段
- 索引与实际对象一致性
- 知识库与运行时的边界一致性
