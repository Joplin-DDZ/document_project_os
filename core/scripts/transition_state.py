from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

from common import (
    load_doc_card,
    load_runtime_contract,
    load_runtime_task_status,
    now_date,
    parse_markdown_field,
    read_text,
    repo_root_from,
    requirement_exists,
    save_doc_card,
    save_runtime_task_status,
    write_text,
)


INTERRUPT_STATUSES = {"blocked", "paused", "cancelled"}


def parse_gate_updates(values: list[str]) -> dict[str, bool]:
    result: dict[str, bool] = {}
    for raw in values:
        if "=" not in raw:
            raise ValueError(f"非法 gate 更新格式：{raw}")
        key, value = raw.split("=", 1)
        normalized = value.strip().lower()
        if normalized not in {"true", "false"}:
            raise ValueError(f"非法 gate 布尔值：{raw}")
        result[key.strip()] = normalized == "true"
    return result


def parse_review_result(task_dir: Path) -> str | None:
    return parse_markdown_field(task_dir / "review.md", "评审结论")


def parse_validation_result(task_dir: Path) -> str | None:
    return parse_markdown_field(task_dir / "validation.md", "验证结论")


def find_transition(contract: dict, current_status: str, target_status: str) -> dict | None:
    transitions = contract["entities"]["runtime_task"].get("transitions", [])
    for transition in transitions:
        if transition["from"] == current_status and transition["to"] == target_status:
            return transition
    return None


def ensure_transition_allowed(
    repo_root: Path,
    contract: dict,
    task_dir: Path,
    card: dict,
    current_status: str,
    target_status: str,
    reason: str | None,
) -> None:
    allowed_statuses = set(contract["entities"]["runtime_task"]["allowed_statuses"])
    if target_status not in allowed_statuses:
        raise ValueError(f"目标状态非法：{target_status}")
    if current_status == target_status:
        raise ValueError(f"当前状态已经是 {target_status}")
    if current_status in {"closed", "cancelled"}:
        raise ValueError(f"{current_status} 为终态，不允许继续流转")

    if target_status in INTERRUPT_STATUSES:
        if not reason:
            raise ValueError(f"切换到 {target_status} 时必须提供 --reason")
        return

    if current_status in {"blocked", "paused"}:
        resume_to = card.get("resume_to")
        if target_status != resume_to:
            raise ValueError(f"{current_status} 恢复时只能回到 resume_to={resume_to}")
        return

    transition = find_transition(contract, current_status, target_status)
    if transition is None:
        raise ValueError(f"不允许从 {current_status} 切换到 {target_status}")

    missing = [item for item in transition.get("requires", []) if not requirement_exists(repo_root, card, item)]
    if missing:
        raise ValueError(f"缺少前置门禁：{', '.join(missing)}")

    if current_status == "reviewing" and target_status == "validating":
        if parse_review_result(task_dir) != "通过":
            raise ValueError("进入 validating 前，review.md 的评审结论必须为“通过”")
    if current_status == "validating" and target_status == "knowledge_syncing":
        if parse_validation_result(task_dir) != "通过":
            raise ValueError("进入 knowledge_syncing 前，validation.md 的验证结论必须为“通过”")


def run_follow_up(repo_root: Path) -> None:
    commands = [
        [sys.executable, str(repo_root / "project-os" / "core" / "scripts" / "sync_indexes.py")],
        [sys.executable, str(repo_root / "project-os" / "core" / "scripts" / "validate_docs.py")],
    ]
    for command in commands:
        subprocess.run(command, cwd=repo_root, check=True)


def backup_paths(paths: list[Path]) -> dict[Path, str]:
    backups: dict[Path, str] = {}
    for path in paths:
        if path.exists():
            backups[path] = read_text(path)
    return backups


def restore_backups(backups: dict[Path, str]) -> None:
    for path, content in backups.items():
        write_text(path, content)


def main() -> int:
    parser = argparse.ArgumentParser(description="Transition runtime task state.")
    parser.add_argument("--task-dir", required=True)
    parser.add_argument("--to", required=True)
    parser.add_argument("--set-gate", action="append", default=[])
    parser.add_argument("--reason")
    args = parser.parse_args()

    repo_root = repo_root_from()
    task_dir = Path(args.task_dir).resolve()
    task_path = task_dir / "task.md"
    if not task_path.exists():
        raise FileNotFoundError(f"task.md not found: {task_path}")

    contract = load_runtime_contract(repo_root)
    card = load_doc_card(task_path)
    current_status = load_runtime_task_status(task_dir)
    if not current_status:
        raise ValueError(f"{task_path} 缺少当前状态")

    gates = dict(card.get("gates", {}))
    gates.update(parse_gate_updates(args.set_gate))
    card["gates"] = gates

    ensure_transition_allowed(repo_root, contract, task_dir, card, current_status, args.to, args.reason)

    if args.to in {"blocked", "paused"} and current_status not in {"blocked", "paused"}:
        card["resume_to"] = current_status
    elif current_status in {"blocked", "paused"} and args.to == card.get("resume_to"):
        card.pop("resume_to", None)
    elif args.to == "cancelled":
        card.pop("resume_to", None)

    backups = backup_paths([task_path])
    try:
        card["last_updated"] = now_date()
        save_doc_card(task_path, card)
        save_runtime_task_status(task_dir, args.to)
        run_follow_up(repo_root)
    except Exception:
        restore_backups(backups)
        try:
            subprocess.run(
                [sys.executable, str(repo_root / "project-os" / "core" / "scripts" / "sync_indexes.py")],
                cwd=repo_root,
                check=True,
            )
        except Exception:
            pass
        raise

    print(f"Runtime task 状态已更新：{current_status} -> {args.to}")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        print(f"ERROR: {exc}")
        raise SystemExit(1)
