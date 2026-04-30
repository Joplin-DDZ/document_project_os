# Sub-Agent 工作流

- 文档类型：规范
- 阅读级别：固定必读
- 更新策略：冻结
- 可修改区域：附录、示例
- 禁止修改：委托协议、子Agent职责定义
- 责任角色：Coordinator / SubAgent
- 最后更新：2026-04-01

## 01. 目的

本文件定义Project OS中主对话与子Agent的委托执行协议。

**核心目标**：
- 保持主对话上下文清洁
- 将任务执行委托给子Agent，防止高熵上下文
- 明确责任边界，实现可追溯的任务执行

## 02. 核心规则：每个任务创建新Agent

**每个任务阶段必须创建新的子agent来处理任务，任务上下文已经在prompt中完整传递。**

### 为什么必须创建新Agent

| 问题 | 根因 | 解决方案 |
|------|------|----------|
| 上下文污染 | 复用agent会携带历史上下文 | 每个任务创建新的专用agent |
| 责任不清 | 使用共享agent导致追踪困难 | 任务专属agent，独立执行 |
| 难以追溯 | 复用agent的输出混杂 | 新agent新上下文，结果清晰 |

### 正确调用方式

```python
# 每个任务阶段都创建新的子agent
Agent(
    description="[任务ID] - [阶段] - [任务名称]",
    prompt="[完整任务上下文]"
)
```

## 03. 子Agent类型

### 3.1 Agent类型定义

| Agent职责 | 触发状态 |
|-----------|----------|
| 生成实施计划 | `planned` |
| 执行代码实现 | `planned → implementing` |
| 执行代码审查 | `implementing → reviewing` |
| 执行构建验证 | `reviewing → validating` |
| 执行知识回写 | `validating → knowledge_syncing` |

### 3.2 各Agent职责

#### planner（计划者）

**触发**：任务进入 `planned` 状态

**职责**：
1. 读取并理解 task.md 和 reading-pack.md
2. 分析用户需求和上下文
3. 生成详细的实施计划（plan.md）
4. 识别依赖、风险和验证步骤

**交付物**：`plan.md`

#### implementer（实现者）

**触发**：从 `planned` 进入 `implementing`

**职责**：
1. 读取并理解 plan.md
2. 按照计划步骤执行代码实现
3. 更新 implementation.md
4. 确保代码符合规范
5. 运行 Flutter Analyze 验证

**必须遵守**：
- 代码规范（函数<50行，文件<800行）
- 命名规范（Dart/Flutter约定）
- 错误处理（所有async操作有try-catch）
- 无硬编码值

**交付物**：`implementation.md`、修改的代码文件

#### reviewer（审查者）

**触发**：从 `implementing` 进入 `reviewing`

**职责**：
1. 读取 implementation.md 和 plan.md
2. 按照 review-criteria.md 执行审查
3. 更新 review.md
4. 返回审查结论

**审查范围**：
- 架构符合性（4项）
- 逻辑合理性（4项）
- 代码质量（5项）

**交付物**：`review.md`

#### validator（验证者）

**触发**：从 `reviewing` 进入 `validating`

**职责**：
1. 读取 review.md
2. 按照 validation-criteria.md 执行验证
3. 更新 validation.md
4. 提供验证证据

**验证内容**：
- 构建验证（Flutter Analyze）
- 功能验证（计划完成、无回归）

**交付物**：`validation.md`

#### knowledge-sync-agent（知识同步者）

**触发**：从 `validating` 进入 `knowledge_syncing`

**职责**：
1. 读取 validation.md
2. 按照 knowledge-sync-criteria.md 执行同步
3. 更新 knowledge-sync.md 和对应知识文档
4. 更新索引

**同步范围**：
- 新能力 → features/
- 架构决策 → architecture/
- 组件规范 → components/
- 约束变更 → constraints/

**交付物**：`knowledge-sync.md`、`closure.md`、更新的知识文档

## 04. 委托协议

### 4.1 标准委托流程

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
   |                                              |--- 读取任务Card
   |                                              |--- 读取相关文档
   |                                              |--- 执行任务
   |                                              |--- 更新文档
   |                                              |--- 验证产出
   |                                              |
   |<-- 返回结构化JSON报告 -----------------------|
   |                                              |
   v                                              v
更新task.md状态                              任务完成
检查报告并推进状态
```

### 4.2 委托消息格式

每次委托必须包含：

```markdown
## 委托任务：[任务ID] - [阶段名称]

### 任务概述
- 任务ID：<id>
- 任务名称：<name>
- 当前状态：<status>
- 目标状态：<target_status>

### 上下文索引
- 任务Card：<path>
- 阅读包：<path>
- 计划文档：<path>
- 相关知识：
  - <knowledge-1-path>
  - <knowledge-2-path>

### 执行规范
- 代码规范：core/engineering-rules.md
- Review标准：core/review-criteria.md
- Validation标准：core/validation-criteria.md

### 具体任务
<详细的任务描述，包括步骤和预期产出>

### 交付物要求
1. 完成<具体产出>
2. 更新<相关文档>
3. 返回结构化报告

### 报告格式
完成时返回JSON格式：
{
  "status": "success|failed",
  "summary": "执行摘要",
  "files_modified": ["文件列表"],
  "documents_updated": ["更新的文档"],
  "issues": ["遇到的问题及解决方案"],
  "verification": "验证结果",
  "next_steps": "下一步建议"
}
```

## 05. 禁止在主对话执行

以下工作**禁止**在主对话中直接执行：

| 禁止项 | 原因 | 正确做法 |
|--------|------|----------|
| 编写业务代码 | 复杂实现应委托 | 创建子agent执行 |
| 执行代码审查 | 审查应有独立视角 | 创建子agent执行 |
| 运行构建验证 | 验证应有标准化流程 | 创建子agent执行 |
| 执行测试 | 测试应有独立环境 | 创建子agent执行 |
| 修改知识库文档 | 知识回写应委托 | 创建子agent执行 |
| 编写实施计划 | 计划应有系统性分析 | 创建子agent执行 |

## 06. 主对话职责

主对话在委托模式下承担以下职责：

1. **任务分发**：根据当前状态决定委托哪个子Agent
2. **上下文组装**：提供完整的任务上下文给子Agent
3. **状态管理**：执行状态转换、更新task.md
4. **结果验证**：验证子Agent返回的报告
5. **流程推进**：决定下一步操作
6. **Agent创建**：为每个阶段创建新的子agent

**主对话始终保持**：清洁的协调视角，不承担具体的代码实现、审查或验证工作。

## 07. Protocol Breach

### 7.1 违规行为

以下行为视为 Protocol Breach：
- 跳过应该使用的子agent
- 自己执行了应该委托的工作
- 忽略子Agent的输出

### 7.2 违规处理

当发生 Protocol Breach 时：

1. **识别 Breach**：发现自己执行了应该委托的工作
2. **回退**：任务状态回退到上一阶段
3. **重做**：创建子agent重新执行
4. **记录**：在任务文档中记录此次 breach

```markdown
# Breach 处理示例

## 场景：自己执行了应该委托的工作
AI: "我自己写计划..."  ← BREACH

正确处理：
1. 回退任务状态到 planned 之前
2. 创建新的子agent
3. 重新执行 planned 阶段
4. 在 task.md 中记录此次 breach
```

## 08. 错误处理

### 8.1 子Agent失败

当子Agent返回 `status: failed` 时：

1. **分析失败原因**
   - 查看 issues 字段
   - 确定是代码问题、环境问题还是规范问题

2. **决定处理方式**
   - 代码问题：修复后重新创建子agent委托
   - 环境问题：在主对话处理环境配置
   - 规范问题：更新规范后继续

3. **重新委托**

### 8.2 超时处理

如果子Agent执行超过预期时间：

1. 检查任务是否还在运行
2. 如果正常，等待完成
3. 如果需要，取消并重新评估任务复杂度

## 09. 执行验收

### 9.1 子Agent报告验收

验收子Agent报告时，检查：

- [ ] status 字段是否为 success
- [ ] files_modified 是否与计划一致
- [ ] documents_updated 是否完整
- [ ] issues 是否为空（或已解决）
- [ ] verification 是否通过

### 9.2 继续流程

子Agent报告验收通过后：

1. **planner完成** → 推进到 implementing，创建 implementer
2. **implementer完成** → 推进到 reviewing，创建 reviewer
3. **reviewer完成** → 检查是否通过，通过则推进到 validating
4. **validator完成** → 检查是否通过，通过则推进到 knowledge_syncing
5. **knowledge-sync-agent完成** → 推进到 closed

## 10. 相关文档

| 文档 | 路径 | 用途 |
|------|------|------|
| 运行时合同 | runtime/workflow/runtime-contract.md | 状态机约束 |
| 状态机规则 | runtime/workflow/state-machine-rules.md | 流转规则 |
| Review标准 | core/review-criteria.md | 审查检查项 |
| Validation标准 | core/validation-criteria.md | 验证检查项 |
| 知识同步标准 | core/knowledge-sync-criteria.md | 同步检查项 |
| Agent规范 | ~/.claude/rules/common/agents.md | 子Agent调用规则 |
