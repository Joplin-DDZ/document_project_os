# Core Index

- 文档类型：核心规范索引
- 阅读级别：固定必读
- 更新策略：冻结
- 可修改区域：导航、附录
- 禁止修改：核心目录、阅读顺序
- 责任角色：Coordinator / Agent
- 最后更新：2026-03-26

## 01. 作用

`core` 只保存跨 Flutter 项目复用的规范、约束、模板和脚本，不保存当前项目事实，也不保存运行中的任务实例。

## 02. 固定必读

1. `project-os/core/architecture-principles.md`
2. `project-os/core/document-protocol.md`
3. `project-os/core/index-protocol.md`
4. `project-os/core/reading-protocol.md`
5. `project-os/core/knowledge-protocol.md`
6. `project-os/core/engineering-rules.md`

## 03. 条件必读

- 涉及 Flutter 分层：`project-os/core/flutter-structure.md`
- 涉及测试：`project-os/core/testing-rules.md`
- 涉及安全或外部接口：`project-os/core/security-rules.md`
- 需要验证证据：`project-os/core/validation-evidence-rules.md`
- 需要执行脚本：`project-os/core/operations-guide.md`
- 需要理解脚本职责：`project-os/core/script-reference.md`
- 需要新建文档：`project-os/core/templates/`
- 需要委托子Agent：`project-os/core/sub-agent-workflow.md`
- 代码实现：`project-os/core/engineering-standards.md`（新增）

## 04. 文档分类（2026-03-31新增）

### 4.1 冻结区（禁止AI自行修改）

| 文档 | 说明 |
|------|------|
| `runtime-contract.md` | 运行时合同，状态机约束定义 |
| `state-machine-rules.md` | 状态机规则 |
| `gate-setting-rules.md` | Gate设置规则 |
| `review-criteria.md` | Review检查标准 |
| `validation-criteria.md` | Validation检查标准 |
| `executable-plan-criteria.md` | Plan可执行性标准 |
| `knowledge-sync-criteria.md` | 知识同步标准 |
| `clarification-protocol.md` | 澄清协议 |
| `sub-agent-workflow.md` | Sub-Agent工作流 |
| `engineering-standards.md` | 工程标准（代码/注释/性能/安全/测试） |

### 4.2 受控更新区（需要明确依据才能修改）

| 文档 | 说明 |
|------|------|
| `operations-guide.md` | 操作指南 |
| `architecture-principles.md` | 架构原则 |
| `flutter-structure.md` | Flutter分层结构 |
| `security-rules.md` | 安全规则 |
| `testing-rules.md` | 测试规则 |

### 4.3 模板区

所有 `templates/` 下的模板为冻结区，修改需要明确依据。

### 4.4 脚本区

所有 `scripts/` 下的脚本为冻结区，修改需要明确依据。
