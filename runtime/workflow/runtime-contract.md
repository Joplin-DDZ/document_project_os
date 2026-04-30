# Runtime Contract

- 文档类型：约束
- 阅读级别：固定必读
- 更新策略：冻结
- 可修改区域：附录、示例
- 禁止修改：状态枚举、字段协议、流转门禁
- 责任角色：Coordinator / Agent
- 最后更新：2026-04-01

## 01. Contract Card

<!-- PROJECT_OS:CARD:START -->
```yaml
entity: runtime_contract
version: 2
events:
  - task_received
  - context_scanned
  - user_clarified
  - plan_ready
  - task_review
  - task_validation
  - knowledge_sync
  - clarification_timeout
entities:
  runtime_task:
    allowed_statuses:
      - received
      - context_loading
      - clarifying
      - planned
      - implementing
      - reviewing
      - validating
      - knowledge_syncing
      - blocked
      - paused
      - cancelled
      - closed
    linear_flow:
      - received
      - context_loading
      - clarifying
      - planned
      - implementing
      - reviewing
      - validating
      - knowledge_syncing
      - closed
    required_fields:
      - entity
      - id
      - name
      - slug
      - source
      - owner
      - targets
      - paths
      - artifacts
      - gates
      - required_reads
      - conditional_reads
      - last_updated
    forbidden_fields:
      - status
    optional_fields:
      - resume_to
    gates:
      - context_scanned
      - user_confirmed
      - plan_ready
      - review_passed
      - validation_passed
      - knowledge_synced
      - clarification_timeout
    transitions:
      - from: received
        to: context_loading
        requires:
          - paths.task
      - from: context_loading
        to: clarifying
        requires:
          - artifacts.reading_pack
      - from: context_loading
        to: planned
        requires:
          - artifacts.reading_pack
          - gates.context_scanned
      - from: clarifying
        to: planned
        requires:
          - paths.clarification
          - gates.user_confirmed
      - from: clarifying
        to: planned
        requires:
          - paths.clarification
          - gates.clarification_timeout
      - from: planned
        to: implementing
        requires:
          - paths.plan
          - gates.plan_ready
      - from: implementing
        to: reviewing
        requires:
          - paths.implementation
      - from: reviewing
        to: implementing
        requires:
          - paths.review
      - from: reviewing
        to: validating
        requires:
          - paths.review
          - gates.review_passed
      - from: validating
        to: implementing
        requires:
          - paths.validation
      - from: validating
        to: knowledge_syncing
        requires:
          - paths.validation
          - gates.validation_passed
      - from: knowledge_syncing
        to: closed
        requires:
          - paths.knowledge_sync
          - paths.closure
          - gates.knowledge_synced
markdown:
  required_metadata:
    - 文档类型
    - 阅读级别
    - 更新策略
    - 责任角色
    - 最后更新
  placeholder_tokens:
    - 待填写
    - 待补充
    - 待执行
```
<!-- PROJECT_OS:CARD:END -->

## 02. 说明

- 该合同只约束运行时任务实例。
- 任务真实状态保存在 `runtime/tasks/<task>/task.md` 的 `- 当前状态：...`
- `status` 字段禁止写入运行时任务 Card。
- `resume_to` 用于 `blocked / paused` 状态的恢复目标，不代表真实状态。
- `knowledge-base` 中的知识 Feature 不是运行时状态机对象。
- `clarification_timeout` gate 用于自动决策场景，详见 `core/clarification-protocol.md`。

## 03. 子Agent执行强制要求

### 3.1 核心规则

**每个任务阶段必须创建新的子agent来处理任务，任务上下文已经在prompt中完整传递。**

```python
# 正确方式
Agent(
    description="[任务ID] - [阶段] - [任务名称]",
    prompt="[完整任务上下文]"
)
```

### 3.2 阶段与子Agent映射

| 阶段 | 子Agent职责 | 禁止行为 |
|------|-------------|----------|
| `planned` | 生成实施计划 | 禁止自行编写计划 |
| `implementing` | 执行代码实现 | 禁止自行编写代码 |
| `reviewing` | 代码审查 | 禁止跳过或自行评审 |
| `validating` | 构建验证 | 禁止自行验证 |
| `knowledge_syncing` | 知识回写 | 禁止自行同步 |

### 3.3 子Agent调用流程

```
主对话                                    子Agent（使用Agent工具创建）
   |                                              |
   |--- 判断当前阶段 → 确定需要的子Agent职责 ------|
   |                                              |
   |--- 组装完整上下文                            |
   |                                              |
   |--- 使用 Agent 工具创建子Agent ──────────────>|
   |        - description: "任务-阶段-名称"       |
   |        - prompt: 完整任务上下文              |
   |        - run_in_background: true            |
   |                                              |
   |<-- 返回结构化JSON报告 -----------------------|
   |                                              |
   v                                              v
更新task.md状态                              任务完成
```

### 3.4 违规处理

**以下行为视为 Protocol Breach：**
- 跳过应该使用的子agent
- 自己执行了应该委托的工作

**处理方式：**
1. 回退任务状态到上一阶段
2. 创建子agent重新执行
3. 在任务文档中记录此次 breach

## 04. 相关文档

- Gate 设置规则：`core/gate-setting-rules.md`
- Clarification 协议：`core/clarification-protocol.md`
- Review 标准：`core/review-criteria.md`
- Validation 标准：`core/validation-criteria.md`
- 子Agent工作流：`core/sub-agent-workflow.md`
- Agent规范：`~/.claude/rules/common/agents.md`
