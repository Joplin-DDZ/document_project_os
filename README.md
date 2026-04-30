# Project OS Root Index

- 文档类型：系统索引
- 阅读级别：固定必读
- 更新策略：冻结
- 可修改区域：目录说明、阅读顺序、附录
- 禁止修改：三域结构、根索引职责
- 责任角色：Coordinator / Agent
- 最后更新：2026-03-28

## 01. Project OS 是什么

**AI 可自主运行的任务管理框架**

让 AI 能从"用户下发任务"到"完成实现并回写知识"全程自主流转，最小化人工干预。

### 核心能力
- **文档驱动**：每个状态有对应模板文档，AI 按模板工作
- **Gate 门禁**：每个状态转换有明确条件，达标才能流转
- **知识沉淀**：实现成果回写知识库，形成可复用资产
- **可验证**：所有 Review/Validation 有明确检查项（参见 `core/review-criteria.md`、`core/validation-criteria.md`）
- **Sub-Agent委托**：任务执行委托给子Agent，保持主对话上下文清洁（参见 `core/sub-agent-workflow.md`）

### AI 自主流转条件
AI 可在满足 Gate 条件时自动推进状态：
- `context_scanned=true` → 自动从 `context_loading` 进入 `planned`
- `plan_ready=true` → 自动从 `planned` 进入 `implementing`
- `review_passed=true` → 自动从 `reviewing` 进入 `validating`
- `validation_passed=true` → 自动从 `validating` 进入 `knowledge_syncing`

禁止自动流转：存在未回答的 clarification 问题、外部依赖未解决、用户明确要求暂停。

## 02. 三域结构

```
project-os/
├── core/                    # 通用规范（回答"怎么做"）
│   ├── templates/           # 运行时文档模板
│   ├── scripts/             # 状态转换/验证脚本
│   ├── review-criteria.md    # Review 检查标准
│   ├── validation-criteria.md
│   ├── gate-setting-rules.md
│   └── ...
├── knowledge-base/          # 项目知识（回答"是什么"）
│   ├── architecture/        # 架构决策、模块地图
│   ├── features/            # 功能能力知识
│   └── components/          # 组件规范
└── runtime/                # 运行时任务（承载任务实例）
    ├── workflow/           # 状态机规则、状态字典
    └── tasks/               # 具体任务实例
```

| 域 | 职责 | 回答 |
|---|------|------|
| `core` | 通用规范和约束 | "应该怎么做" |
| `knowledge-base` | 项目稳定知识 | "这个项目是什么" |
| `runtime` | 任务实例和状态流转 | "当前任务在哪" |

## 03. 状态机流程

```
received → context_loading → clarifying ←→ planned → implementing → reviewing → validating → knowledge_syncing → closed
                                    ↑              ↓
                                    └──────────────┘
```

| 状态 | 含义 | 关键产物 |
|------|------|----------|
| `received` | 用户下发任务 | task.md |
| `context_loading` | 扫描知识库 | reading-pack.md |
| `clarifying` | 等待用户决策 | clarification.md |
| `planned` | 上下文明确 | plan.md |
| `implementing` | 正在实现 | implementation.md |
| `reviewing` | 代码审查 | review.md |
| `validating` | 验证构建 | validation.md |
| `knowledge_syncing` | 回写知识库 | knowledge-sync.md |
| `closed` | 任务完成 | closure.md |

**Gate 门禁**：状态转换必须满足的前置条件
- `context_scanned` - 知识扫描完成
- `user_confirmed` - 用户澄清确认（或超时自动决策）
- `plan_ready` - Plan 通过可执行性检查（参见 `core/executable-plan-criteria.md`）
- `review_passed` - Review 所有项通过（参见 `core/review-criteria.md`）
- `validation_passed` - Validation 所有项通过（参见 `core/validation-criteria.md`）
- `knowledge_synced` - 知识已回写（参见 `core/knowledge-sync-criteria.md`）
- `clarification_timeout` - 澄清超时，AI 已自动决策（参见 `core/clarification-protocol.md`）

## 04. AI 工作流程

### 标准流程
1. **接收任务** → 创建 `runtime/tasks/<task-id>/task.md`
2. **加载上下文** → `context_loading`，生成 reading-pack.md
3. **如有歧义** → 进入 `clarifying`，等待用户决策（超时 48h 提醒，7 天自动决策，参见 `core/clarification-protocol.md`）
4. **制定计划** → `planned`，生成 plan.md（按 `core/executable-plan-criteria.md` 检查可执行性）
5. **实现** → `implementing`，按 plan 执行
6. **审查** → `reviewing`，按 `core/review-criteria.md` 检查
7. **验证** → `validating`，按 `core/validation-criteria.md` 验证
8. **知识沉淀** → `knowledge_syncing`，按 `core/knowledge-sync-criteria.md` 回写
9. **关闭** → `closed`，清理并更新索引

### AI 自动流转
当 Gate 条件满足时，AI 可自动执行状态转换（参见 `core/gate-setting-rules.md`）：
```bash
# AI 自动流转示例
python project-os/core/scripts/transition_state.py \
  --task-dir project-os/runtime/tasks/<task-id> \
  --to planned \
  --set-gate context_scanned=true
```

### 关键脚本
```bash
# 创建任务
python project-os/core/scripts/create_task.py --id 001 --name "名称" --goal "目标"

# 推进状态（设置 Gate）
python project-os/core/scripts/transition_state.py --task-dir <path> --to <state> --set-gate <gate>=true

# 验证文档
python project-os/core/scripts/validate_docs.py
```

## 05. 阅读顺序

**AI 首次介入项目时：**
1. `project-os/INDEX.md`（本文件）
2. `project-os/core/INDEX.md`
3. `project-os/runtime/workflow/INDEX.md`
4. `project-os/knowledge-base/INDEX.md`

**接手任务时：**
1. 阅读 `runtime/tasks/<task-id>/task.md`
2. 阅读 `runtime/tasks/<task-id>/reading-pack.md`
3. 按当前状态进入对应工作流程

## 06. 验证命令

创建或修改文档后，运行验证：
```bash
python project-os/core/scripts/validate_docs.py
```

验证通过才能继续状态流转。
