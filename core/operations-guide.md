# 操作指南

- 文档类型：项目
- 阅读级别：参考阅读
- 更新策略：受控更新
- 可修改区域：命令、流程、附录
- 禁止修改：标题结构
- 责任角色：Coordinator / Agent
- 最后更新：2026-03-28

## 01. 最小闭环

01. 用户下发任务目标
02. 创建运行时任务实例
03. 生成 Reading Pack 并扫描知识库
04. 如有阻塞，进入 `clarifying` 并和用户确认
05. 形成计划后进入实现
06. 完成 review、validation、knowledge sync
07. 关闭任务并刷新索引

## 02. 常用命令

> ⚠️ **路径规则**：所有脚本必须使用绝对路径执行，避免工作目录变化导致路径解析错误。

01. 创建知识 Feature
`python D:/DevProject/CodeX/harness_-flutter/project-os/core/scripts/create_feature.py --id 001 --name "名称" --module sample_module`

02. 创建运行时任务
`python D:/DevProject/CodeX/harness_-flutter/project-os/core/scripts/create_task.py --id 001 --name "名称" --goal "用户目标" --module sample_module`

03. 刷新 Reading Pack
`python D:/DevProject/CodeX/harness_-flutter/project-os/core/scripts/build_reading_pack.py --task-dir D:/DevProject/CodeX/harness_-flutter/project-os/runtime/tasks/001-example --event context_scanned`

04. 推进状态（设置 Gate）
`python D:/DevProject/CodeX/harness_-flutter/project-os/core/scripts/transition_state.py --task-dir D:/DevProject/CodeX/harness_-flutter/project-os/runtime/tasks/001-example --to planned --set-gate context_scanned=true`

05. 刷新索引
`python D:/DevProject/CodeX/harness_-flutter/project-os/core/scripts/sync_indexes.py`

06. 全量校验
`python D:/DevProject/CodeX/harness_-flutter/project-os/core/scripts/validate_docs.py`

## 03. 运行时任务推进顺序

01. `received -> context_loading`
02. `context_loading -> planned`
03. `planned -> implementing`
04. `implementing -> reviewing`
05. `reviewing -> validating`
06. `validating -> knowledge_syncing`
07. `knowledge_syncing -> closed`

## 04. 阻塞处理

01. 如果知识扫描后无法确定方案，进入 `clarifying`
02. 澄清文档里只记录关键问题和用户决策
03. 未拿到用户关键决策，不得绕过继续实现
04. 详见 `core/clarification-protocol.md`

## 05. 关闭条件

01. `review.md` 结论为"通过"（依据 `core/review-criteria.md`）
02. `validation.md` 结论为"通过"（依据 `core/validation-criteria.md`）
03. `knowledge-sync.md` 已写明回写位置和完成情况
04. `closure.md` 已说明交付结果和后续事项
05. `validate_docs.py` 返回 `0 warnings`

## 06. AI 自动化流程

### 6.1 Gate 设置规则

| Gate | 设置者 | 触发时机 |
|------|--------|----------|
| context_scanned | AI | build_reading_pack.py 完成 |
| user_confirmed | AI/用户 | 用户回复 clarification 后 |
| plan_ready | AI | plan 通过可执行性检查 |
| review_passed | AI | review.md 所有项"通过" |
| validation_passed | AI | validation.md 所有项"通过" |
| knowledge_synced | AI | knowledge-sync.md 标记完成 |
| clarification_timeout | AI | 澄清超时后自动决策 |

详见 `core/gate-setting-rules.md`

### 6.2 AI 执行状态转换流程

```
1. 完成当前状态的文档工作
2. 验证所有门禁条件
3. 调用 transition_state.py --to <target> --set-gate <gate>=true
4. 检查转换结果
5. 如失败，修复问题后重试
```

### 6.3 可自动流转的场景

- context_scanned=true 时，自动从 context_loading -> planned
- plan_ready=true 时，自动从 planned -> implementing
- review_passed=true 时，自动从 reviewing -> validating
- validation_passed=true 时，自动从 validating -> knowledge_syncing

禁止自动流转：存在未回答的 clarification、用户明确要求暂停、外部依赖未解决

## 07. Sub-Agent 委托模式（2026-03-31新增）

### 7.1 为什么需要委托

| 问题 | 根因 | 解决方案 |
|------|------|----------|
| 上下文膨胀 | 多轮任务导致上下文混乱 | 子Agent独立上下文 |
| 责任不清 | 主对话同时协调和执行 | 委托后子Agent全权负责 |
| 难以追溯 | 混合操作难以追踪 | 子Agent返回结构化报告 |

### 7.2 子Agent类型

| Agent | 职责 | 触发状态 |
|-------|------|----------|
| `implementer` | 执行代码实现 | `planned → implementing` |
| `reviewer` | 执行代码审查 | `implementing → reviewing` |
| `validator` | 执行构建验证 | `reviewing → validating` |
| `knowledge-sync-agent` | 执行知识回写 | `validating → knowledge_syncing` |

### 7.3 委托执行流程

```
主对话                          子Agent
   |                               |
   |--- 委托任务（完整上下文） ------>|
   |                               |--- 读取任务Card
   |                               |--- 读取相关文档
   |                               |--- 理解任务目标
   |                               |--- 执行任务
   |                               |--- 更新文档
   |                               |--- 验证产出
   |                               |
   |<-- 返回结构化报告 --------------|
   |                               |
   v                               v
更新task.md                    任务完成
推进状态
```

### 7.4 禁止在主对话执行

以下工作**禁止**在主对话中直接执行：

| 禁止项 | 原因 | 解决方案 |
|--------|------|----------|
| 编写业务代码 | 复杂实现应委托 | 委托implementer |
| 执行代码审查 | 审查应有独立视角 | 委托reviewer |
| 运行构建验证 | 验证应有标准化流程 | 委托validator |
| 执行测试 | 测试应有独立环境 | 委托validator |
| 修改知识库文档 | 知识回写应委托 | 委托knowledge-sync-agent |

### 7.5 委托消息格式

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
- 相关知识：
  - <knowledge-1-path>

### 执行规范
- 代码规范：core/engineering-rules.md
- Review标准：core/review-criteria.md
- Validation标准：core/validation-criteria.md

### 具体任务
<详细的任务描述>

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

详见：`core/sub-agent-workflow.md`
