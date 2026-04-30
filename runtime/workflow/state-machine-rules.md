# Runtime State Machine Rules

- 文档类型：约束
- 阅读级别：固定必读
- 更新策略：冻结
- 可修改区域：附录、示例
- 禁止修改：流转规则、门禁规则
- 责任角色：Coordinator / Agent
- 最后更新：2026-03-28

## 01. 核心原则

- 任务实例只能由用户触发
- 知识库只提供上下文，不承担流转
- 遇到关键阻塞必须回到用户决策
- 没有完成知识同步，不得关闭任务
- AI 可在满足条件时自动流转状态

## 02. 主流转

`received -> context_loading -> planned -> implementing -> reviewing -> validating -> knowledge_syncing -> closed`

## 03. 分支流转

- `context_loading -> clarifying`：上下文不够，需用户决策
- `clarifying -> planned`：用户明确答复后继续
- `reviewing -> implementing`：review 不通过回退
- `validating -> implementing`：验证失败回退
- 任意未终态可转 `blocked / paused / cancelled`
- `blocked / paused` 恢复时，必须回到进入阻塞前保存的 `resume_to`
- `cancelled` 为终态，不再参与后续流转

## 04. 强门禁

- 从 `context_loading` 进入 `planned` 前，必须完成 Reading Pack，并确认知识扫描已完成
- 从 `clarifying` 进入 `planned` 前，必须把关键问题和用户决策写入 `clarification.md`
- 从 `planned` 进入 `implementing` 前，必须有可执行 `plan.md`
- 从 `implementing` 进入 `reviewing` 前，必须更新 `implementation.md`
- 从 `reviewing` 进入 `validating` 前，`review.md` 的结论必须为"通过"
- 从 `validating` 进入 `knowledge_syncing` 前，`validation.md` 的结论必须为"通过"
- 从 `knowledge_syncing` 进入 `closed` 前，必须完成知识回写并更新 `closure.md`

## 05. AI 自动化范围

### 5.1 可自动流转的条件

| 当前状态 | 目标状态 | 必要条件 |
|----------|----------|----------|
| `context_loading` | `planned` | reading_pack 存在 AND context_scanned=true |
| `planned` | `implementing` | plan 存在 AND plan_ready=true |
| `implementing` | `reviewing` | implementation 存在 |
| `reviewing` | `validating` | review 通过 AND review_passed=true |
| `validating` | `knowledge_syncing` | validation 通过 AND validation_passed=true |
| `knowledge_syncing` | `closed` | knowledge_sync 完成 AND knowledge_synced=true |

### 5.2 禁止自动流转

| 情况 | 原因 |
|------|------|
| 存在未回答的 clarification 问题 | 用户决策必需的 |
| 外部依赖未解决 | 非 AI 能控制 |
| 用户明确要求暂停 | 用户意愿 |

## 06. resume_to 规则

进入 `blocked` 或 `paused` 时：
- 必须设置 `resume_to` 为目标状态
- `resume_to` 记录在 `task.md` 的 `optional_fields` 中
- 恢复时检查 `resume_to` 并转换到该状态
- 恢复后清除 `resume_to` 字段

## 07. Gate 设置规则

详见 `core/gate-setting-rules.md`

## 08. Clarification 死锁预防

详见 `core/clarification-protocol.md`
