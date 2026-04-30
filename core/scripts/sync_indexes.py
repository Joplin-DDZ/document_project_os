from __future__ import annotations

import argparse

from common import (
    MARKER_KNOWLEDGE_FEATURE_TABLE_END,
    MARKER_KNOWLEDGE_FEATURE_TABLE_START,
    MARKER_PROJECT_ACTIVE_RUNTIME_TASKS_END,
    MARKER_PROJECT_ACTIVE_RUNTIME_TASKS_START,
    MARKER_RUNTIME_ACTIVE_TASKS_END,
    MARKER_RUNTIME_ACTIVE_TASKS_START,
    MARKER_RUNTIME_BLOCKED_TASKS_END,
    MARKER_RUNTIME_BLOCKED_TASKS_START,
    MARKER_RUNTIME_FINISHED_TASKS_END,
    MARKER_RUNTIME_FINISHED_TASKS_START,
    find_knowledge_feature_dirs,
    find_runtime_task_dirs,
    knowledge_base_root,
    load_doc_card,
    load_runtime_task_status,
    now_date,
    read_text,
    replace_between_markers,
    save_doc_card,
    to_repo_style,
    update_markdown_date,
    write_text,
    repo_root_from,
)


OPEN_STATUSES = {
    "received",
    "context_loading",
    "clarifying",
    "planned",
    "implementing",
    "reviewing",
    "validating",
    "knowledge_syncing",
    "blocked",
    "paused",
}
ACTIVE_STATUSES = {
    "received",
    "context_loading",
    "clarifying",
    "planned",
    "implementing",
    "reviewing",
    "validating",
    "knowledge_syncing",
}
BLOCKED_STATUSES = {"blocked", "paused"}
FINISHED_STATUSES = {"closed", "cancelled"}


def row_or_empty(rows: list[list[str]]) -> list[list[str]]:
    return rows or [["-", "-", "-", "-", "-"]]


def render_table(rows: list[list[str]]) -> str:
    lines = [
        "| Task ID | 名称 | 状态 | 目标模块 | 说明 |",
        "|---------|------|------|----------|------|",
    ]
    for row in row_or_empty(rows):
        lines.append("| " + " | ".join(row) + " |")
    return "\n".join(lines)


def render_feature_table(rows: list[list[str]]) -> str:
    lines = [
        "| Feature ID | 名称 | 模块 | 说明 |",
        "|------------|------|------|------|",
    ]
    for row in rows or [["-", "-", "-", "-"]]:
        lines.append("| " + " | ".join(row) + " |")
    return "\n".join(lines)


def task_note(status: str) -> str:
    if status == "knowledge_syncing":
        return "正在把稳定结果回写知识库"
    if status == "closed":
        return "已完成实现、验证与知识同步"
    if status == "cancelled":
        return "任务已取消"
    if status == "blocked":
        return "存在阻塞，待用户或外部条件明确"
    if status == "paused":
        return "任务已暂停，待后续恢复"
    if status == "clarifying":
        return "正在等待用户明确关键决策"
    return "任务正在流转中"


def sync_runtime_task_index(repo_root):
    task_index_path = repo_root / "project-os" / "runtime" / "tasks" / "INDEX.md"
    task_dirs = find_runtime_task_dirs(repo_root)
    active_rows: list[list[str]] = []
    blocked_rows: list[list[str]] = []
    finished_rows: list[list[str]] = []
    open_task_ids: list[str] = []
    open_bullets: list[str] = []

    feature_task_map: dict[str, list[str]] = {}

    for task_dir in task_dirs:
        card = load_doc_card(task_dir / "task.md")
        status = load_runtime_task_status(task_dir) or ""
        modules = " / ".join(card.get("targets", {}).get("modules", [])) or "无"
        row = [str(card["id"]), str(card["name"]), status, modules, task_note(status)]
        if status in BLOCKED_STATUSES:
            blocked_rows.append(row)
        elif status in FINISHED_STATUSES:
            finished_rows.append(row)
        else:
            active_rows.append(row)
        if status in OPEN_STATUSES:
            open_task_ids.append(str(card["id"]))
            open_bullets.append(f"- `{card['id']}`：{card['name']}，当前状态 `{status}`")
        for feature_id in card.get("targets", {}).get("knowledge_features", []):
            feature_task_map.setdefault(str(feature_id), []).append(str(card["id"]))

    task_index_text = read_text(task_index_path)
    task_index_text = replace_between_markers(
        task_index_text,
        MARKER_RUNTIME_ACTIVE_TASKS_START,
        MARKER_RUNTIME_ACTIVE_TASKS_END,
        render_table(active_rows),
    )
    task_index_text = replace_between_markers(
        task_index_text,
        MARKER_RUNTIME_BLOCKED_TASKS_START,
        MARKER_RUNTIME_BLOCKED_TASKS_END,
        render_table(blocked_rows),
    )
    task_index_text = replace_between_markers(
        task_index_text,
        MARKER_RUNTIME_FINISHED_TASKS_START,
        MARKER_RUNTIME_FINISHED_TASKS_END,
        render_table(finished_rows),
    )
    write_text(task_index_path, task_index_text)
    update_markdown_date(task_index_path)

    project_index_path = knowledge_base_root(repo_root) / "INDEX.md"
    project_card = load_doc_card(project_index_path)
    project_card["active_runtime_task_ids"] = open_task_ids
    project_card["last_updated"] = now_date()
    save_doc_card(project_index_path, project_card)

    project_index_text = read_text(project_index_path)
    bullets = "\n".join(open_bullets) or "- 当前无打开中的运行时任务"
    project_index_text = replace_between_markers(
        project_index_text,
        MARKER_PROJECT_ACTIVE_RUNTIME_TASKS_START,
        MARKER_PROJECT_ACTIVE_RUNTIME_TASKS_END,
        bullets,
    )
    write_text(project_index_path, project_index_text)
    update_markdown_date(project_index_path)
    return feature_task_map


def sync_knowledge_features(repo_root, feature_task_map: dict[str, list[str]]):
    feature_rows: list[list[str]] = []
    for feature_dir in find_knowledge_feature_dirs(repo_root):
        card = load_doc_card(feature_dir / "INDEX.md")
        card["related_runtime_tasks"] = sorted(feature_task_map.get(str(card["id"]), []))
        card["last_updated"] = now_date()
        save_doc_card(feature_dir / "INDEX.md", card)
        feature_rows.append(
            [
                str(card["id"]),
                str(card["name"]),
                " / ".join(card.get("modules", [])) or "无",
                f"关联运行时任务 {len(card.get('related_runtime_tasks', []))} 个",
            ]
        )

    features_index_path = knowledge_base_root(repo_root) / "features" / "INDEX.md"
    text = read_text(features_index_path)
    text = replace_between_markers(
        text,
        MARKER_KNOWLEDGE_FEATURE_TABLE_START,
        MARKER_KNOWLEDGE_FEATURE_TABLE_END,
        render_feature_table(feature_rows),
    )
    write_text(features_index_path, text)
    update_markdown_date(features_index_path)


def main() -> int:
    parser = argparse.ArgumentParser(description="Sync indexes for Project OS.")
    parser.parse_args()

    repo_root = repo_root_from()
    feature_task_map = sync_runtime_task_index(repo_root)
    sync_knowledge_features(repo_root, feature_task_map)
    print("Indexes synced.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
