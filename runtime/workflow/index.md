# Runtime Workflow Index

- 文档类型：流程索引
- 阅读级别：固定必读
- 更新策略：冻结
- 可修改区域：导航、附录
- 禁止修改：流程边界、阅读顺序
- 责任角色：Coordinator / Agent
- 最后更新：2026-04-01

## 01. 必读清单

01. `runtime-contract.md`
02. `status-dictionary.md`
03. `state-machine-rules.md`
04. `document-update-triggers.md`
05. `core/sub-agent-workflow.md`
06. `~/.claude/rules/common/agents.md`

## 02. 核心规则

**每个任务阶段必须创建新的子agent来处理任务，任务上下文已经在prompt中完整传递。**

```python
# 正确方式
Agent(
    description="[任务ID] - [阶段] - [任务名称]",
    prompt="[完整任务上下文]"
)
```

## 03. Sub-Agent模式

当任务进入以下阶段时，**必须**使用 `Agent` 工具创建新的子Agent执行：

| 阶段 | 子Agent职责 | 禁止行为 |
|------|-------------|----------|
| `planned` | 生成实施计划 | 自行编写计划 |
| `implementing` | 执行代码实现 | 自行编写代码 |
| `reviewing` | 代码审查 | 跳过或自行评审 |
| `validating` | 构建验证 | 自行验证 |
| `knowledge_syncing` | 知识回写 | 自行同步 |

## 04. 子Agent调用规则

### 4.1 标准流程

```
判断阶段 → 确定需要的子Agent职责 → 组装完整上下文 → 创建新的Agent → 等待完成 → 验证报告 → 推进状态
```

### 4.2 Protocol Breach

以下行为视为 Protocol Breach：
- 跳过应该使用的子agent
- 自己执行了应该委托的工作

详见：`core/sub-agent-workflow.md` 和 `~/.claude/rules/common/agents.md`
