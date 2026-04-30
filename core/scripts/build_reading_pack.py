from __future__ import annotations

import argparse
from pathlib import Path

from common import (
    load_doc_card,
    now_date,
    now_datetime,
    read_text,
    render_reading_pack,
    repo_root_from,
    save_doc_card,
    unique_docs,
    write_text,
)


def collect_conditional_docs(card: dict, events: list[str]) -> list[dict[str, str]]:
    matched: list[dict[str, str]] = []
    event_set = set(events)
    for item in card.get("conditional_reads", []):
        item_events = set(item.get("events", []))
        if not item_events.intersection(event_set):
            continue
        for doc in item.get("docs", []):
            matched.append(
                {
                    "id": str(item.get("id", "")),
                    "path": str(doc["path"]),
                    "reason": str(doc["reason"]),
                }
            )
    return matched


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate a Reading Pack for a runtime task.")
    parser.add_argument("--task-dir", required=True, help="Runtime task directory")
    parser.add_argument(
        "--event",
        action="append",
        dest="events",
        default=[],
        help="Event name. Can be repeated. Defaults to context_scanned.",
    )
    args = parser.parse_args()

    repo_root = repo_root_from()
    task_dir = Path(args.task_dir).resolve()
    task_path = task_dir / "task.md"
    if not task_path.exists():
        raise FileNotFoundError(f"task.md not found: {task_path}")

    card = load_doc_card(task_path)
    events = args.events or ["context_scanned"]
    required_docs = unique_docs(
        [
            {
                "id": str(item.get("id", "")),
                "path": str(item["path"]),
                "reason": str(item["reason"]),
            }
            for item in card.get("required_reads", [])
        ]
    )
    conditional_docs = unique_docs(collect_conditional_docs(card, events))
    generated_at = now_datetime()
    reading_pack = render_reading_pack(
        task_id=str(card["id"]),
        task_name=str(card["name"]),
        generated_at=generated_at,
        events=events,
        required_docs=required_docs,
        conditional_docs=conditional_docs,
        targets=card.get("targets", {}),
    )

    reading_pack_path = task_dir / "reading-pack.md"
    write_text(reading_pack_path, reading_pack)
    card.setdefault("artifacts", {})
    card["artifacts"]["reading_pack"] = card.get("paths", {}).get("reading_pack")
    card["last_updated"] = now_date()
    save_doc_card(task_path, card)

    print(f"Reading Pack updated: {reading_pack_path.relative_to(repo_root)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
