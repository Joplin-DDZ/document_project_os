# Gate Setting Rules

- 文档类型：规则
- 阅读级别：固定必读
- 更新策略：冻结
- 责任角色：Agent（自动）/ 用户（手动）
- 最后更新：2026-04-01

## 01. 目的

本文件明确每个 Gate 的设置者、触发时机和设置命令。

## 02. Gate 定义

| Gate | 设置者 | 触发时机 | 设置命令 |
|------|--------|----------|----------|
| `context_scanned` | AI | `build_reading_pack.py` 完成知识扫描 | `--set-gate context_scanned=true` |
| `user_confirmed` | AI/用户 | 用户回复 clarification 后 | `--set-gate user_confirmed=true` |
| `plan_ready` | AI | plan 通过可执行性检查 | `--set-gate plan_ready=true` |
| `review_passed` | AI | review.md 所有项"通过" | `--set-gate review_passed=true` |
| `validation_passed` | AI | validation.md 所有项"通过" | `--set-gate validation_passed=true` |
| `knowledge_synced` | AI | knowledge-sync.md 标记完成 | `--set-gate knowledge_synced=true` |
| `clarification_timeout` | AI | 澄清超时后自动决策 | `--set-gate clarification_timeout=true` |

## 02.1 Agent 执行强制要求

| 阶段 | 必须使用的 Agent | 强制要求 |
|------|-----------------|----------|
| `planned` | planner | 必须使用 planner agent 生成计划 |
| `implementing` | tdd-guide | 必须使用 tdd-guide agent 指导实现 |
| `reviewing` | code-reviewer | **必须使用 code-reviewer agent**，禁止自行评审 |
| `validating` | e2e-runner / build-error-resolver | **必须使用对应 Agent**，禁止自行验证 |

**违规处理**：跳过 Agent 视为 Protocol Breach，必须回退阶段重做。

## 03. AI 执行状态转换的标准流程

### 3.1 标准流程

1. **完成当前状态的文档工作**
   - 按模板生成/更新所有必需的运行时文档

2. **验证所有门禁条件**
   - 对照 Gate 定义检查是否满足所有条件

3. **执行状态转换**
   ```bash
   python project-os/core/scripts/transition_state.py \
     --task-dir project-os/runtime/tasks/<task-dir> \
     --to <target_state> \
     --set-gate <gate_name>=true
   ```

4. **检查转换结果**
   - 验证 `task.md` 状态已更新
   - 验证 gate 已正确设置

5. **如失败，修复问题后重试**
   - 检查错误信息
   - 修复后重新执行转换命令

### 3.2 自动流转条件

AI 可自动流转的状态转换：

| 当前状态 | 目标状态 | 条件 |
|----------|----------|------|
| `context_loading` | `planned` | `reading_pack` 存在 AND `context_scanned=true` |
| `planned` | `implementing` | `plan` 存在 AND `plan_ready=true` |
| `implementing` | `reviewing` | `implementation` 存在 |
| `reviewing` | `validating` | `review` 通过 AND `review_passed=true` |
| `validating` | `knowledge_syncing` | `validation` 通过 AND `validation_passed=true` |
| `knowledge_syncing` | `closed` | `knowledge_sync` 完成 AND `knowledge_synced=true` |

### 3.3 禁止自动流转

以下情况必须等待用户介入：

| 情况 | 原因 |
|------|------|
| 存在未回答的 clarification 问题 | 用户决策必需的 |
| 外部依赖未解决 | 非 AI 能控制 |
| 用户明确要求暂停 | 用户意愿 |

### 3.4 Blocked/Paused 恢复规则

进入 `blocked` 或 `paused` 时：
1. 必须设置 `resume_to` 字段为目标状态
2. 恢复时检查 `resume_to` 并转换到该状态
3. 恢复后清除 `resume_to` 字段
