from __future__ import annotations

import argparse
import subprocess
import sys

from common import (
    components_root,
    find_component_doc,
    knowledge_features_root,
    load_doc_card,
    now_date,
    now_datetime,
    project_os_root,
    render_card_block,
    render_reading_pack,
    repo_root_from,
    runtime_tasks_root,
    slugify,
    task_dir_name,
    unique_docs,
    write_text,
)


def build_feature_path_map(repo_root) -> dict[str, str]:
    mapping: dict[str, str] = {}
    for feature_dir in knowledge_features_root(repo_root).iterdir():
        if not feature_dir.is_dir():
            continue
        index_path = feature_dir / "INDEX.md"
        if not index_path.exists():
            continue
        card = load_doc_card(index_path)
        if card.get("entity") == "knowledge_feature":
            mapping[str(card["id"])] = f"/project-os/knowledge-base/features/{feature_dir.name}/INDEX.md"
    return mapping


def build_required_reads(
    repo_root,
    modules: list[str],
    feature_ids: list[str],
    components: list[str],
) -> list[dict]:
    reads: list[dict] = [
        {"id": "root-index", "path": "/project-os/INDEX.md", "reason": "先建立 Project OS 根结构"},
        {"id": "core-index", "path": "/project-os/core/INDEX.md", "reason": "理解通用规范与约束"},
        {"id": "reading-protocol", "path": "/project-os/core/reading-protocol.md", "reason": "理解阅读顺序"},
        {"id": "runtime-index", "path": "/project-os/runtime/INDEX.md", "reason": "理解运行时域职责"},
        {"id": "runtime-workflow-index", "path": "/project-os/runtime/workflow/INDEX.md", "reason": "理解状态机入口"},
        {"id": "runtime-contract", "path": "/project-os/runtime/workflow/runtime-contract.md", "reason": "理解运行时字段和门禁"},
        {"id": "runtime-state-machine", "path": "/project-os/runtime/workflow/state-machine-rules.md", "reason": "理解主流转和回退规则"},
        {"id": "knowledge-base-index", "path": "/project-os/knowledge-base/INDEX.md", "reason": "进入项目知识库"},
        {"id": "project-overview", "path": "/project-os/knowledge-base/project/overview.md", "reason": "了解项目背景"},
        {"id": "project-current-status", "path": "/project-os/knowledge-base/project/current-status.md", "reason": "了解项目当前状态"},
        {"id": "architecture-index", "path": "/project-os/knowledge-base/architecture/INDEX.md", "reason": "了解项目架构入口"},
        {"id": "module-map", "path": "/project-os/knowledge-base/architecture/module-map.md", "reason": "理解能力边界"},
    ]
    feature_path_map = build_feature_path_map(repo_root)
    for feature_id in feature_ids:
        reads.append(
            {
                "id": f"knowledge-feature-{feature_id}",
                "path": feature_path_map[feature_id],
                "reason": f"理解 {feature_id} 相关稳定知识",
            }
        )
    for component in components:
        component_doc = find_component_doc(repo_root, component)
        if component_doc is None:
            continue
        reads.append(
            {
                "id": f"component-{component}",
                "path": f"/project-os/knowledge-base/components/{component_doc.name}",
                "reason": f"确认组件 {component} 的使用约束",
            }
        )
    return unique_docs(reads)


def build_conditional_reads() -> list[dict]:
    return [
        {
            "id": "context-decision-log",
            "events": ["context_scanned"],
            "docs": [
                {"path": "/project-os/knowledge-base/architecture/decision-log.md", "reason": "检查历史决策是否冲突"},
            ],
        },
        {
            "id": "task-review-rules",
            "events": ["task_review"],
            "docs": [
                {"path": "/project-os/core/architecture-principles.md", "reason": "review 时检查架构符合性"},
                {"path": "/project-os/core/engineering-rules.md", "reason": "review 时检查实现约束"},
            ],
        },
        {
            "id": "task-validation-rules",
            "events": ["task_validation"],
            "docs": [
                {"path": "/project-os/core/testing-rules.md", "reason": "验证前检查测试规范"},
                {"path": "/project-os/core/validation-evidence-rules.md", "reason": "验证前检查证据要求"},
            ],
        },
        {
            "id": "knowledge-sync-rules",
            "events": ["knowledge_sync"],
            "docs": [
                {"path": "/project-os/core/knowledge-protocol.md", "reason": "同步前确认知识库边界"},
                {"path": "/project-os/knowledge-base/INDEX.md", "reason": "选择合适的知识沉淀位置"},
            ],
        },
    ]


def build_task_markdown(card: dict, goal: str) -> str:
    modules = " / ".join(card["targets"]["modules"])
    feature_text = " / ".join(card["targets"]["knowledge_features"]) or "无"
    component_text = " / ".join(card["targets"]["components"]) or "无"
    return f"""# {card['id']} {card['name']}

- 文档类型：运行时任务
- 阅读级别：固定必读
- 更新策略：受控更新
- 可修改区域：状态行、Task Card、当前理解、阻塞与决策
- 禁止修改：标题结构
- 责任角色：Coordinator / Builder
- 最后更新：{card['last_updated']}

## 01. 当前状态

- 当前状态：received

## 02. Runtime Task Card

{render_card_block(card)}

## 03. 用户目标

{goal}

## 04. 当前理解

- 本次任务目标模块：{modules}
- 关联知识 Feature：{feature_text}
- 关联组件：{component_text}
- 当前默认动作：先扫描知识库并生成 Reading Pack

## 05. 阻塞与决策

- 当前阻塞：无
- 若在阅读后发现关键不确定项，转入 `clarifying`
"""


def build_clarification_doc(task_id: str) -> str:
    return f"""# {task_id} Clarification

- 文档类型：运行时澄清
- 阅读级别：参考阅读
- 更新策略：实时更新
- 责任角色：Coordinator / Agent
- 最后更新：{now_date()}

## 01. 进入澄清的原因

- 当前尚未进入澄清流程

## 02. 需要用户决策的问题

| 序号 | 问题 | 影响范围 | 建议选项 |
|------|------|----------|----------|
| 01 | 待补充 | 待补充 | 待补充 |

## 03. 用户答复

- 待补充

## 04. 结论

- 待补充
"""


def build_plan_doc(task_id: str, goal: str) -> str:
    return f"""# {task_id} Plan

- 文档类型：运行时计划
- 阅读级别：参考阅读
- 更新策略：实时更新
- 责任角色：Coordinator / Builder
- 最后更新：{now_date()}

## 01. 任务目标

{goal}

## 02. 上下文依据

- 待补充

## 03. 实施步骤

| 序号 | 步骤 | 输出 | 风险 |
|------|------|------|------|
| 01 | 待补充 | 待补充 | 待补充 |

## 04. 验证方式

- 待补充

## 05. 进入实现条件

- 待补充
"""


def build_simple_doc(title: str, doc_type: str, role: str, body: str) -> str:
    return f"""# {title}

- 文档类型：{doc_type}
- 阅读级别：参考阅读
- 更新策略：实时更新
- 责任角色：{role}
- 最后更新：{now_date()}

{body}
"""


def build_review_doc(task_id: str) -> str:
    return build_simple_doc(
        f"{task_id} Review",
        "运行时评审",
        "Reviewer / Agent",
        """## 01. 评审范围

- 待补充

## 02. 检查结果

| 序号 | 检查项 | 结果 | 说明 |
|------|--------|------|------|
| 01 | 架构符合性 | 待补充 | 待补充 |
| 02 | 逻辑合理性 | 待补充 | 待补充 |

## 03. 问题清单

- 待补充

## 04. 评审结论

- 评审结论：待补充""",
    )


def build_validation_doc(task_id: str) -> str:
    return build_simple_doc(
        f"{task_id} Validation",
        "运行时验证",
        "Builder / QA",
        """## 01. 验证范围

- 待补充

## 02. 证据

| 序号 | 类型 | 内容 |
|------|------|------|
| 01 | 命令 | 待补充 |
| 02 | 环境 | 待补充 |

## 03. 结果

| 序号 | 检查项 | 结果 | 说明 |
|------|--------|------|------|
| 01 | 待补充 | 待补充 | 待补充 |

## 04. 结论

- 验证结论：待补充""",
    )


def build_knowledge_sync_doc(task_id: str) -> str:
    return build_simple_doc(
        f"{task_id} Knowledge Sync",
        "知识同步",
        "Knowledge Agent",
        """## 01. 同步目标

- 待补充

## 02. 回写位置

| 序号 | 目标文档 | 更新内容 |
|------|----------|----------|
| 01 | 待补充 | 待补充 |

## 03. 完成情况

- 已完成：待补充
- 未完成：待补充

## 04. 结论

- 待补充""",
    )


def build_closure_doc(task_id: str) -> str:
    return build_simple_doc(
        f"{task_id} Closure",
        "运行时结项",
        "Coordinator",
        """## 01. 结项摘要

- 待补充

## 02. 交付结果

| 序号 | 项目 | 结果 |
|------|------|------|
| 01 | 实现 | 待补充 |
| 02 | Review | 待补充 |
| 03 | Validation | 待补充 |
| 04 | Knowledge Sync | 待补充 |

## 03. 后续事项

- 待补充""",
    )


def main() -> int:
    parser = argparse.ArgumentParser(description="Create a runtime task instance from user goal.")
    parser.add_argument("--id", required=True)
    parser.add_argument("--name", required=True)
    parser.add_argument("--goal", required=True)
    parser.add_argument("--module", action="append", dest="modules", required=True)
    parser.add_argument("--feature", action="append", dest="features", default=[])
    parser.add_argument("--component", action="append", dest="components", default=[])
    parser.add_argument("--slug")
    parser.add_argument("--owner", default="coordinator")
    parser.add_argument("--source", default="user")
    args = parser.parse_args()

    repo_root = repo_root_from()
    slug = args.slug or slugify(args.name, "runtime-task")
    task_dir = runtime_tasks_root(repo_root) / task_dir_name(args.id, slug)
    if task_dir.exists():
        raise FileExistsError(f"task dir already exists: {task_dir}")

    feature_path_map = build_feature_path_map(repo_root)
    for feature_id in args.features:
        if feature_id not in feature_path_map:
            raise FileNotFoundError(f"knowledge feature not found: {feature_id}")

    for component in args.components:
        component_path = find_component_doc(repo_root, component)
        if component_path is None or not component_path.exists():
            raise FileNotFoundError(f"component doc not found for id: {component}")

    root = f"/project-os/runtime/tasks/{task_dir.name}"
    card = {
        "entity": "runtime_task",
        "id": args.id,
        "name": args.name,
        "slug": slug,
        "source": args.source,
        "owner": args.owner,
        "targets": {
            "modules": args.modules,
            "knowledge_features": args.features,
            "components": args.components,
        },
        "paths": {
            "task": f"{root}/task.md",
            "reading_pack": f"{root}/reading-pack.md",
            "clarification": f"{root}/clarification.md",
            "plan": f"{root}/plan.md",
            "implementation": f"{root}/implementation.md",
            "review": f"{root}/review.md",
            "validation": f"{root}/validation.md",
            "knowledge_sync": f"{root}/knowledge-sync.md",
            "closure": f"{root}/closure.md",
        },
        "artifacts": {
            "reading_pack": f"{root}/reading-pack.md",
        },
        "gates": {
            "context_scanned": False,
            "user_confirmed": False,
            "plan_ready": False,
            "review_passed": False,
            "validation_passed": False,
            "knowledge_synced": False,
        },
        "required_reads": build_required_reads(repo_root, args.modules, args.features, args.components),
        "conditional_reads": build_conditional_reads(),
        "last_updated": now_date(),
    }

    write_text(task_dir / "task.md", build_task_markdown(card, args.goal))
    reading_pack = render_reading_pack(
        task_id=args.id,
        task_name=args.name,
        generated_at=now_datetime(),
        events=["context_scanned"],
        required_docs=card["required_reads"],
        conditional_docs=[
            {
                "id": item["id"],
                "path": doc["path"],
                "reason": doc["reason"],
            }
            for item in card["conditional_reads"]
            if "context_scanned" in item["events"]
            for doc in item["docs"]
        ],
        targets=card["targets"],
    )
    write_text(task_dir / "reading-pack.md", reading_pack)
    write_text(task_dir / "clarification.md", build_clarification_doc(args.id))
    write_text(task_dir / "plan.md", build_plan_doc(args.id, args.goal))
    write_text(
        task_dir / "implementation.md",
        build_simple_doc(
            f"{args.id} Implementation",
            "运行时实现",
            "Builder",
            """## 01. 实现摘要

- 待补充

## 02. 关键改动

| 序号 | 改动点 | 位置 | 说明 |
|------|--------|------|------|
| 01 | 待补充 | 待补充 | 待补充 |

## 03. 架构符合性说明

- 待补充

## 04. 风险与后续

- 待补充""",
        ),
    )
    write_text(task_dir / "review.md", build_review_doc(args.id))
    write_text(task_dir / "validation.md", build_validation_doc(args.id))
    write_text(task_dir / "knowledge-sync.md", build_knowledge_sync_doc(args.id))
    write_text(task_dir / "closure.md", build_closure_doc(args.id))

    subprocess.run([sys.executable, str(project_os_root(repo_root) / "core" / "scripts" / "sync_indexes.py")], cwd=repo_root, check=True)
    subprocess.run([sys.executable, str(project_os_root(repo_root) / "core" / "scripts" / "validate_docs.py")], cwd=repo_root, check=True)

    print(f"Runtime task created: {task_dir.relative_to(repo_root)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
