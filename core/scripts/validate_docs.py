from __future__ import annotations

import argparse
from pathlib import Path

from common import (
    ValidationMessage,
    components_root,
    core_root,
    find_component_doc,
    find_knowledge_feature_dirs,
    find_runtime_task_dirs,
    knowledge_base_root,
    knowledge_features_root,
    load_doc_card,
    load_project_status,
    load_runtime_contract,
    load_runtime_task_status,
    markdown_has_placeholder,
    markdown_metadata,
    parse_markdown_field,
    read_text,
    repo_root_from,
    requirement_exists,
    resolve_repo_path,
    runtime_root,
    runtime_tasks_root,
    status_rank,
    workflow_root,
)


PROJECT_ALLOWED_STATUSES = {"bootstrapping", "active", "blocked", "paused", "archived"}
PROJECT_REQUIRED_FIELDS = [
    "entity",
    "id",
    "name",
    "display_name",
    "summary",
    "default_lane",
    "owner",
    "modules",
    "paths",
    "required_reads",
    "active_runtime_task_ids",
    "open_questions",
    "last_updated",
]
PROJECT_FORBIDDEN_FIELDS = {"status"}

KNOWLEDGE_FEATURE_REQUIRED_FIELDS = [
    "entity",
    "id",
    "name",
    "slug",
    "owner",
    "modules",
    "components",
    "related_runtime_tasks",
    "paths",
    "last_updated",
]
KNOWLEDGE_FEATURE_FORBIDDEN_FIELDS = {"status"}


def add(messages: list[ValidationMessage], level: str, message: str) -> None:
    messages.append(ValidationMessage(level=level, message=message))


def validate_required_fields(card: dict, required_fields: list[str], label: str, messages: list[ValidationMessage]) -> None:
    for field in required_fields:
        if field not in card:
            add(messages, "error", f"{label} 缺少卡片字段：{field}")


def validate_forbidden_fields(card: dict, forbidden_fields: set[str], label: str, messages: list[ValidationMessage]) -> None:
    for field in forbidden_fields:
        if field in card:
            add(messages, "error", f"{label} 不允许出现字段：{field}")


def validate_markdown_file(path: Path, required_metadata: list[str], messages: list[ValidationMessage]) -> None:
    if not path.exists():
        add(messages, "error", f"缺少 Markdown 文件：{path}")
        return
    content = read_text(path)
    if not content.startswith("# "):
        add(messages, "error", f"{path} 缺少 H1 标题")
    metadata = markdown_metadata(path)
    for key in required_metadata:
        if key not in metadata:
            add(messages, "error", f"{path} 缺少元信息字段：{key}")


def validate_all_markdown(repo_root: Path, required_metadata: list[str], messages: list[ValidationMessage]) -> None:
    for path in sorted((repo_root / "project-os").rglob("*.md")):
        validate_markdown_file(path, required_metadata, messages)


def validate_read_items(repo_root: Path, items: list, name: str, messages: list[ValidationMessage]) -> None:
    if not isinstance(items, list):
        add(messages, "error", f"{name} 必须是列表")
        return
    for item in items:
        if not isinstance(item, dict):
            add(messages, "error", f"{name} 包含非结构化阅读项")
            continue
        for field in ["id", "path", "reason"]:
            if field not in item:
                add(messages, "error", f"{name} 缺少字段：{field}")
        path = item.get("path")
        if isinstance(path, str) and not resolve_repo_path(repo_root, path).exists():
            add(messages, "error", f"{name} 引用的文档不存在：{path}")


def validate_conditional_reads(repo_root: Path, items: list, allowed_events: set[str], name: str, messages: list[ValidationMessage]) -> None:
    if not isinstance(items, list):
        add(messages, "error", f"{name} 必须是列表")
        return
    for item in items:
        if not isinstance(item, dict):
            add(messages, "error", f"{name} 包含非结构化条件阅读项")
            continue
        for field in ["id", "events", "docs"]:
            if field not in item:
                add(messages, "error", f"{name} 缺少字段：{field}")
        for event in item.get("events", []):
            if event not in allowed_events:
                add(messages, "error", f"{name} 使用未知事件：{event}")
        docs = item.get("docs", [])
        if not isinstance(docs, list):
            add(messages, "error", f"{name} 的 docs 必须是列表")
            continue
        for doc in docs:
            if not isinstance(doc, dict):
                add(messages, "error", f"{name} 的 docs 包含非结构化项")
                continue
            if "path" not in doc or "reason" not in doc:
                add(messages, "error", f"{name} 的 docs 缺少 path 或 reason")
                continue
            if not resolve_repo_path(repo_root, str(doc["path"])).exists():
                add(messages, "error", f"{name} 引用的条件文档不存在：{doc['path']}")


def validate_project(repo_root: Path, required_metadata: list[str], messages: list[ValidationMessage]) -> None:
    project_index = knowledge_base_root(repo_root) / "INDEX.md"
    card = load_doc_card(project_index)
    status = load_project_status(repo_root)
    validate_required_fields(card, PROJECT_REQUIRED_FIELDS, "project card", messages)
    validate_forbidden_fields(card, PROJECT_FORBIDDEN_FIELDS, "project card", messages)
    if card.get("entity") != "project":
        add(messages, "error", "project card entity 必须为 project")
    if status not in PROJECT_ALLOWED_STATUSES:
        add(messages, "error", f"project 当前状态非法：{status}")
    if not isinstance(card.get("modules"), list) or not card.get("modules"):
        add(messages, "error", "project card.modules 必须为非空列表")
    if not isinstance(card.get("active_runtime_task_ids"), list):
        add(messages, "error", "project card.active_runtime_task_ids 必须为列表")
    validate_read_items(repo_root, card.get("required_reads", []), "project.required_reads", messages)
    for path in card.get("paths", {}).values():
        if not resolve_repo_path(repo_root, str(path)).exists():
            add(messages, "error", f"project 固定路径不存在：{path}")


def validate_knowledge_features(repo_root: Path, required_metadata: list[str], messages: list[ValidationMessage]) -> dict[str, list[str]]:
    related_from_tasks: dict[str, list[str]] = {}
    for task_dir in find_runtime_task_dirs(repo_root):
        task_card = load_doc_card(task_dir / "task.md")
        for feature_id in task_card.get("targets", {}).get("knowledge_features", []):
            related_from_tasks.setdefault(str(feature_id), []).append(str(task_card["id"]))

    for feature_dir in find_knowledge_feature_dirs(repo_root):
        index_path = feature_dir / "INDEX.md"
        card = load_doc_card(index_path)
        validate_required_fields(card, KNOWLEDGE_FEATURE_REQUIRED_FIELDS, f"{feature_dir.name} card", messages)
        validate_forbidden_fields(card, KNOWLEDGE_FEATURE_FORBIDDEN_FIELDS, f"{feature_dir.name} card", messages)
        if card.get("entity") != "knowledge_feature":
            add(messages, "error", f"{feature_dir.name} entity 必须为 knowledge_feature")
        if not isinstance(card.get("modules"), list) or not card.get("modules"):
            add(messages, "error", f"{feature_dir.name} modules 必须为非空列表")
        if not isinstance(card.get("components"), list):
            add(messages, "error", f"{feature_dir.name} components 必须为列表")
        if not isinstance(card.get("related_runtime_tasks"), list):
            add(messages, "error", f"{feature_dir.name} related_runtime_tasks 必须为列表")

        for path in card.get("paths", {}).values():
            if not resolve_repo_path(repo_root, str(path)).exists():
                add(messages, "error", f"{feature_dir.name} 路径不存在：{path}")

        expected_related = sorted(related_from_tasks.get(str(card["id"]), []))
        actual_related = sorted([str(item) for item in card.get("related_runtime_tasks", [])])
        if actual_related != expected_related:
            add(messages, "error", f"{feature_dir.name} related_runtime_tasks 与运行时任务实际关联不一致，请运行 sync_indexes.py")

        for component in card.get("components", []):
            component_path = find_component_doc(repo_root, str(component))
            if component_path is None or not component_path.exists():
                add(messages, "error", f"{feature_dir.name} 关联组件不存在：{component}")

    for task_dir in knowledge_features_root(repo_root).rglob("tasks"):
        if task_dir.is_dir():
            add(messages, "error", f"knowledge-base 中不允许存在运行时 tasks 目录：{task_dir}")

    return related_from_tasks


def validate_runtime_task(repo_root: Path, task_dir: Path, contract: dict, messages: list[ValidationMessage]) -> None:
    task_path = task_dir / "task.md"
    card = load_doc_card(task_path)
    status = load_runtime_task_status(task_dir)
    entity_rule = contract["entities"]["runtime_task"]
    placeholder_tokens = contract["markdown"].get("placeholder_tokens", [])
    required_metadata = contract["markdown"]["required_metadata"]
    required_docs = [
        task_dir / "task.md",
        task_dir / "reading-pack.md",
        task_dir / "clarification.md",
        task_dir / "plan.md",
        task_dir / "implementation.md",
        task_dir / "review.md",
        task_dir / "validation.md",
        task_dir / "knowledge-sync.md",
        task_dir / "closure.md",
    ]

    validate_required_fields(card, entity_rule["required_fields"], f"{task_dir.name} card", messages)
    validate_forbidden_fields(card, set(entity_rule.get("forbidden_fields", [])), f"{task_dir.name} card", messages)
    if card.get("entity") != "runtime_task":
        add(messages, "error", f"{task_dir.name} entity 必须为 runtime_task")
    if status not in set(entity_rule["allowed_statuses"]):
        add(messages, "error", f"{task_dir.name} 当前状态非法：{status}")
    for path in required_docs:
        validate_markdown_file(path, required_metadata, messages)

    for path in card.get("paths", {}).values():
        if not resolve_repo_path(repo_root, str(path)).exists():
            add(messages, "error", f"{task_dir.name} 路径不存在：{path}")
    for path in card.get("artifacts", {}).values():
        if not resolve_repo_path(repo_root, str(path)).exists():
            add(messages, "error", f"{task_dir.name} artifact 不存在：{path}")

    validate_read_items(repo_root, card.get("required_reads", []), f"{task_dir.name}.required_reads", messages)
    validate_conditional_reads(
        repo_root,
        card.get("conditional_reads", []),
        set(contract.get("events", [])),
        f"{task_dir.name}.conditional_reads",
        messages,
    )

    for feature_id in card.get("targets", {}).get("knowledge_features", []):
        matches = [path for path in find_knowledge_feature_dirs(repo_root) if load_doc_card(path / "INDEX.md").get("id") == feature_id]
        if not matches:
            add(messages, "error", f"{task_dir.name} 关联知识 Feature 不存在：{feature_id}")
    for component in card.get("targets", {}).get("components", []):
        component_path = find_component_doc(repo_root, str(component))
        if component_path is None or not component_path.exists():
            add(messages, "error", f"{task_dir.name} 关联组件不存在：{component}")

    linear_rank = status_rank(contract, "runtime_task", status or "")
    rank_context = status_rank(contract, "runtime_task", "context_loading")
    rank_clarifying = status_rank(contract, "runtime_task", "clarifying")
    rank_planned = status_rank(contract, "runtime_task", "planned")
    rank_implementing = status_rank(contract, "runtime_task", "implementing")
    rank_reviewing = status_rank(contract, "runtime_task", "reviewing")
    rank_validating = status_rank(contract, "runtime_task", "validating")
    rank_syncing = status_rank(contract, "runtime_task", "knowledge_syncing")
    rank_closed = status_rank(contract, "runtime_task", "closed")

    if linear_rank >= rank_context:
        if markdown_has_placeholder(task_dir / "reading-pack.md", placeholder_tokens):
            add(messages, "error", f"{task_dir.name} 已进入 context_loading 及以上，但 reading-pack.md 仍有占位内容")
    if status == "clarifying":
        if markdown_has_placeholder(task_dir / "clarification.md", placeholder_tokens):
            add(messages, "error", f"{task_dir.name} 已进入 clarifying，但 clarification.md 仍有占位内容")
    if linear_rank >= rank_implementing:
        if markdown_has_placeholder(task_dir / "plan.md", placeholder_tokens):
            add(messages, "error", f"{task_dir.name} 已进入 implementing 及以上，但 plan.md 仍有占位内容")
        if card.get("gates", {}).get("plan_ready") is not True:
            add(messages, "error", f"{task_dir.name} 已进入 implementing 及以上，但 gates.plan_ready 不是 true")
    if linear_rank >= rank_reviewing:
        if markdown_has_placeholder(task_dir / "implementation.md", placeholder_tokens):
            add(messages, "error", f"{task_dir.name} 已进入 reviewing 及以上，但 implementation.md 仍有占位内容")
    if linear_rank >= rank_validating:
        if markdown_has_placeholder(task_dir / "review.md", placeholder_tokens):
            add(messages, "error", f"{task_dir.name} 已进入 validating 及以上，但 review.md 仍有占位内容")
        if parse_markdown_field(task_dir / "review.md", "评审结论") != "通过":
            add(messages, "error", f"{task_dir.name} 已进入 validating 及以上，但 review.md 的评审结论不是“通过”")
        if card.get("gates", {}).get("review_passed") is not True:
            add(messages, "error", f"{task_dir.name} 已进入 validating 及以上，但 gates.review_passed 不是 true")
    if linear_rank >= rank_syncing:
        if markdown_has_placeholder(task_dir / "validation.md", placeholder_tokens):
            add(messages, "error", f"{task_dir.name} 已进入 knowledge_syncing 及以上，但 validation.md 仍有占位内容")
        if parse_markdown_field(task_dir / "validation.md", "验证结论") != "通过":
            add(messages, "error", f"{task_dir.name} 已进入 knowledge_syncing 及以上，但 validation.md 的验证结论不是“通过”")
        if card.get("gates", {}).get("validation_passed") is not True:
            add(messages, "error", f"{task_dir.name} 已进入 knowledge_syncing 及以上，但 gates.validation_passed 不是 true")
    if linear_rank >= rank_closed:
        if markdown_has_placeholder(task_dir / "knowledge-sync.md", placeholder_tokens):
            add(messages, "error", f"{task_dir.name} 已关闭，但 knowledge-sync.md 仍有占位内容")
        if markdown_has_placeholder(task_dir / "closure.md", placeholder_tokens):
            add(messages, "error", f"{task_dir.name} 已关闭，但 closure.md 仍有占位内容")
        if card.get("gates", {}).get("knowledge_synced") is not True:
            add(messages, "error", f"{task_dir.name} 已关闭，但 gates.knowledge_synced 不是 true")

    if status in {"blocked", "paused"} and not card.get("resume_to"):
        add(messages, "error", f"{task_dir.name} 当前为 {status}，但缺少 resume_to")


def validate_sync_outputs(repo_root: Path, messages: list[ValidationMessage]) -> None:
    project_card = load_doc_card(knowledge_base_root(repo_root) / "INDEX.md")
    open_task_ids: list[str] = []
    for task_dir in find_runtime_task_dirs(repo_root):
        status = load_runtime_task_status(task_dir)
        card = load_doc_card(task_dir / "task.md")
        if status not in {"closed", "cancelled"}:
            # Ensure id is string for consistent comparison
            task_id = str(card["id"])
            open_task_ids.append(task_id)
    card_ids = [str(x) for x in project_card.get("active_runtime_task_ids", [])]
    if sorted(card_ids) != sorted(open_task_ids):
        add(messages, "error", "project.active_runtime_task_ids 与实际打开中的运行时任务不一致，请运行 sync_indexes.py")


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate Project OS documents.")
    parser.parse_args()

    repo_root = repo_root_from()
    contract = load_runtime_contract(repo_root)
    required_metadata = contract["markdown"]["required_metadata"]
    messages: list[ValidationMessage] = []

    validate_all_markdown(repo_root, required_metadata, messages)
    validate_project(repo_root, required_metadata, messages)
    validate_knowledge_features(repo_root, required_metadata, messages)
    for task_dir in find_runtime_task_dirs(repo_root):
        validate_runtime_task(repo_root, task_dir, contract, messages)
    validate_sync_outputs(repo_root, messages)

    errors = [item for item in messages if item.level == "error"]
    warnings = [item for item in messages if item.level == "warning"]
    for item in warnings:
        print(f"WARN: {item.message}")
    for item in errors:
        print(f"ERROR: {item.message}")
    if errors:
        print(f"Validation failed with {len(errors)} errors.")
        return 1
    print(f"Validation passed with {len(warnings)} warnings.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
