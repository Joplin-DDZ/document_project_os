from __future__ import annotations

import ast
import re
from collections import OrderedDict
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Any


class YamlError(Exception):
    pass


CARD_START = "<!-- PROJECT_OS:CARD:START -->"
CARD_END = "<!-- PROJECT_OS:CARD:END -->"

MARKER_KNOWLEDGE_FEATURE_TABLE_START = "<!-- PROJECT_OS:KNOWLEDGE_FEATURE_TABLE:START -->"
MARKER_KNOWLEDGE_FEATURE_TABLE_END = "<!-- PROJECT_OS:KNOWLEDGE_FEATURE_TABLE:END -->"
MARKER_PROJECT_ACTIVE_RUNTIME_TASKS_START = "<!-- PROJECT_OS:PROJECT_ACTIVE_RUNTIME_TASKS:START -->"
MARKER_PROJECT_ACTIVE_RUNTIME_TASKS_END = "<!-- PROJECT_OS:PROJECT_ACTIVE_RUNTIME_TASKS:END -->"
MARKER_RUNTIME_ACTIVE_TASKS_START = "<!-- PROJECT_OS:RUNTIME_ACTIVE_TASKS:START -->"
MARKER_RUNTIME_ACTIVE_TASKS_END = "<!-- PROJECT_OS:RUNTIME_ACTIVE_TASKS:END -->"
MARKER_RUNTIME_BLOCKED_TASKS_START = "<!-- PROJECT_OS:RUNTIME_BLOCKED_TASKS:START -->"
MARKER_RUNTIME_BLOCKED_TASKS_END = "<!-- PROJECT_OS:RUNTIME_BLOCKED_TASKS:END -->"
MARKER_RUNTIME_FINISHED_TASKS_START = "<!-- PROJECT_OS:RUNTIME_FINISHED_TASKS:START -->"
MARKER_RUNTIME_FINISHED_TASKS_END = "<!-- PROJECT_OS:RUNTIME_FINISHED_TASKS:END -->"


@dataclass
class ValidationMessage:
    level: str
    message: str


def now_date() -> str:
    return datetime.now().strftime("%Y-%m-%d")


def now_datetime() -> str:
    return datetime.now().strftime("%Y-%m-%d %H:%M")


def repo_root_from(start: Path | None = None) -> Path:
    current = (start or Path.cwd()).resolve()
    for candidate in [current, *current.parents]:
        if (candidate / "project-os").exists():
            return candidate
    raise FileNotFoundError("repo root not found")


def project_os_root(repo_root: Path) -> Path:
    return repo_root / "project-os"


def core_root(repo_root: Path) -> Path:
    return project_os_root(repo_root) / "core"


def knowledge_base_root(repo_root: Path) -> Path:
    return project_os_root(repo_root) / "knowledge-base"


def runtime_root(repo_root: Path) -> Path:
    return project_os_root(repo_root) / "runtime"


def workflow_root(repo_root: Path) -> Path:
    return runtime_root(repo_root) / "workflow"


def runtime_tasks_root(repo_root: Path) -> Path:
    return runtime_root(repo_root) / "tasks"


def knowledge_features_root(repo_root: Path) -> Path:
    return knowledge_base_root(repo_root) / "features"


def components_root(repo_root: Path) -> Path:
    return knowledge_base_root(repo_root) / "components"


def knowledge_root(repo_root: Path) -> Path:
    return knowledge_base_root(repo_root) / "knowledge"


def normalize_repo_style(path: str) -> str:
    normalized = path.replace("\\", "/")
    if not normalized.startswith("/"):
        normalized = "/" + normalized.lstrip("/")
    return normalized


def resolve_repo_path(repo_root: Path, path: str) -> Path:
    return repo_root / normalize_repo_style(path).lstrip("/")


def to_repo_style(repo_root: Path, path: Path) -> str:
    return "/" + path.resolve().relative_to(repo_root.resolve()).as_posix()


def slugify(value: str, fallback: str) -> str:
    lowered = value.strip().lower()
    slug = re.sub(r"[^a-z0-9]+", "-", lowered).strip("-")
    return slug or fallback


def task_dir_name(task_id: str, slug: str) -> str:
    # New format: 001-slug (序号在前，移除 TASKRUN-YYYYMMDD- 前缀)
    # task_id is just the sequence number like "001"
    return f"{task_id}-{slug}"


def feature_dir_name(feature_id: str, slug: str) -> str:
    # New format: 001-slug (序号在前，移除 FEAT-WATCH- 等前缀)
    # feature_id is just the sequence number like "001"
    return f"{feature_id}-{slug}"


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def write_text(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content.rstrip() + "\n", encoding="utf-8")


def parse_scalar(raw: str) -> Any:
    value = raw.strip()
    if value == "":
        return ""
    if value in {"null", "~"}:
        return None
    if value == "true":
        return True
    if value == "false":
        return False
    if value in {"[]", "{}"}:
        return [] if value == "[]" else {}
    if value.startswith(("'", '"')) and value.endswith(("'", '"')) and len(value) >= 2:
        return ast.literal_eval(value)
    if re.fullmatch(r"-?\d+", value):
        return int(value)
    if value.startswith("[") and value.endswith("]"):
        return ast.literal_eval(value)
    return value


def _prepare_yaml_lines(text: str) -> list[tuple[int, str]]:
    lines: list[tuple[int, str]] = []
    for raw in text.splitlines():
        if not raw.strip():
            continue
        stripped = raw.lstrip(" ")
        if stripped.startswith("#"):
            continue
        indent = len(raw) - len(stripped)
        if "\t" in raw:
            raise YamlError("tabs are not supported in yaml")
        lines.append((indent, stripped))
    return lines


def _is_mapping_item(text: str) -> bool:
    return bool(re.match(r"^[^:]+:(\s+.*)?$", text))


def _parse_block(lines: list[tuple[int, str]], index: int, indent: int) -> tuple[Any, int]:
    if index >= len(lines):
        return None, index
    current_indent, current_text = lines[index]
    if current_indent < indent:
        return None, index
    if current_text.startswith("- "):
        return _parse_sequence(lines, index, current_indent)
    return _parse_mapping(lines, index, current_indent, None)


def _parse_mapping(
    lines: list[tuple[int, str]], index: int, indent: int, initial: dict[str, Any] | None
) -> tuple[dict[str, Any], int]:
    result: dict[str, Any] = OrderedDict(initial or {})
    while index < len(lines):
        current_indent, text = lines[index]
        if current_indent < indent:
            break
        if current_indent > indent:
            raise YamlError(f"invalid mapping indent: {text}")
        if text.startswith("- "):
            break
        if ":" not in text:
            raise YamlError(f"invalid mapping item: {text}")
        key, rest = text.split(":", 1)
        key = key.strip()
        rest = rest.strip()
        index += 1
        if rest == "":
            if index < len(lines) and lines[index][0] > current_indent:
                value, index = _parse_block(lines, index, lines[index][0])
            else:
                value = None
        else:
            value = parse_scalar(rest)
        result[key] = value
    return result, index


def _parse_sequence(lines: list[tuple[int, str]], index: int, indent: int) -> tuple[list[Any], int]:
    result: list[Any] = []
    while index < len(lines):
        current_indent, text = lines[index]
        if current_indent < indent:
            break
        if current_indent > indent:
            raise YamlError(f"invalid sequence indent: {text}")
        if not text.startswith("- "):
            break
        body = text[2:].strip()
        index += 1
        if body == "":
            if index < len(lines) and lines[index][0] > current_indent:
                value, index = _parse_block(lines, index, lines[index][0])
            else:
                value = None
            result.append(value)
            continue
        if _is_mapping_item(body):
            key, rest = body.split(":", 1)
            key = key.strip()
            rest = rest.strip()
            item: dict[str, Any] = OrderedDict()
            if rest == "":
                if index < len(lines) and lines[index][0] > current_indent:
                    value, index = _parse_block(lines, index, lines[index][0])
                else:
                    value = None
            else:
                value = parse_scalar(rest)
            item[key] = value
            if index < len(lines) and lines[index][0] > current_indent:
                item, index = _parse_mapping(lines, index, lines[index][0], item)
            result.append(item)
            continue
        result.append(parse_scalar(body))
    return result, index


def load_yaml_from_text(text: str) -> Any:
    lines = _prepare_yaml_lines(text)
    if not lines:
        return {}
    data, index = _parse_block(lines, 0, lines[0][0])
    if index != len(lines):
        raise YamlError("yaml not fully parsed")
    return data


def _quote_if_needed(value: str) -> str:
    if value == "":
        return '""'
    if any(token in value for token in [": ", "#", "{", "}", "[", "]"]) or value.startswith((" ", "-", "!", "@")):
        return repr(value)
    return value


def _dump_scalar(value: Any) -> str:
    if value is None:
        return "null"
    if value is True:
        return "true"
    if value is False:
        return "false"
    return str(value)


def dump_yaml(value: Any, indent: int = 0) -> str:
    lines: list[str] = []
    prefix = " " * indent
    if isinstance(value, dict):
        if not value:
            return f"{prefix}{{}}"
        for key, item in value.items():
            if isinstance(item, dict):
                if not item:
                    lines.append(f"{prefix}{key}: {{}}")
                    continue
                lines.append(f"{prefix}{key}:")
                lines.append(dump_yaml(item, indent + 2))
            elif isinstance(item, list):
                if not item:
                    lines.append(f"{prefix}{key}: []")
                    continue
                lines.append(f"{prefix}{key}:")
                lines.append(dump_yaml(item, indent + 2))
            else:
                rendered = _quote_if_needed(str(item)) if isinstance(item, str) else _dump_scalar(item)
                lines.append(f"{prefix}{key}: {rendered}")
    elif isinstance(value, list):
        if not value:
            return f"{prefix}[]"
        for item in value:
            if isinstance(item, dict):
                first = True
                for key, val in item.items():
                    if first:
                        if isinstance(val, (dict, list)):
                            lines.append(f"{prefix}- {key}:")
                            lines.append(dump_yaml(val, indent + 4))
                        else:
                            rendered = _quote_if_needed(str(val)) if isinstance(val, str) else _dump_scalar(val)
                            lines.append(f"{prefix}- {key}: {rendered}")
                        first = False
                    else:
                        if isinstance(val, (dict, list)):
                            lines.append(f"{prefix}  {key}:")
                            lines.append(dump_yaml(val, indent + 4))
                        else:
                            rendered = _quote_if_needed(str(val)) if isinstance(val, str) else _dump_scalar(val)
                            lines.append(f"{prefix}  {key}: {rendered}")
            else:
                rendered = _quote_if_needed(str(item)) if isinstance(item, str) else _dump_scalar(item)
                lines.append(f"{prefix}- {rendered}")
    else:
        lines.append(f"{prefix}{_dump_scalar(value)}")
    return "\n".join(lines)


def render_card_block(data: dict[str, Any]) -> str:
    return "\n".join([CARD_START, "```yaml", dump_yaml(data), "```", CARD_END])


def extract_card_text(markdown: str) -> str:
    start = markdown.find(CARD_START)
    end = markdown.find(CARD_END)
    if start == -1 or end == -1 or end < start:
        raise ValueError("card block not found")
    body = markdown[start + len(CARD_START):end].strip()
    if body.startswith("```yaml"):
        body = body[len("```yaml"):].strip()
    if body.endswith("```"):
        body = body[:-3].strip()
    return body


def load_doc_card(path: Path) -> dict[str, Any]:
    return load_yaml_from_text(extract_card_text(read_text(path)))


def replace_card_block(markdown: str, data: dict[str, Any]) -> str:
    start = markdown.find(CARD_START)
    end = markdown.find(CARD_END)
    if start == -1 or end == -1 or end < start:
        raise ValueError("card block not found")
    return markdown[:start] + render_card_block(data) + markdown[end + len(CARD_END):]


def save_doc_card(path: Path, data: dict[str, Any]) -> None:
    write_text(path, replace_card_block(read_text(path), data))


def markdown_metadata(path: Path) -> dict[str, str]:
    metadata: dict[str, str] = {}
    for line in read_text(path).splitlines()[1:20]:
        if not line.startswith("- "):
            if line.strip():
                break
            continue
        body = line[2:]
        if "：" in body:
            key, value = body.split("：", 1)
            metadata[key.strip()] = value.strip()
    return metadata


def parse_markdown_field(path: Path, label: str) -> str | None:
    match = re.search(rf"^- {re.escape(label)}：(.+)$", read_text(path), flags=re.MULTILINE)
    return match.group(1).strip() if match else None


def replace_markdown_field(path: Path, label: str, value: str) -> None:
    new_text, count = re.subn(
        rf"^- {re.escape(label)}：.+$",
        f"- {label}：{value}",
        read_text(path),
        count=1,
        flags=re.MULTILINE,
    )
    if count == 0:
        raise ValueError(f"{path} 缺少字段：{label}")
    write_text(path, new_text)


def replace_between_markers(text: str, start_marker: str, end_marker: str, replacement: str) -> str:
    start = text.find(start_marker)
    end = text.find(end_marker)
    if start == -1 or end == -1 or end < start:
        raise ValueError("marker block not found")
    start_end = start + len(start_marker)
    block = "\n" + replacement.strip("\n") + "\n"
    return text[:start_end] + block + text[end:]


def update_markdown_date(path: Path, date_value: str | None = None) -> None:
    replace_markdown_field(path, "最后更新", date_value or now_date())


def load_project_status(repo_root: Path) -> str | None:
    return parse_markdown_field(knowledge_base_root(repo_root) / "INDEX.md", "当前状态")


def save_project_status(repo_root: Path, status: str) -> None:
    replace_markdown_field(knowledge_base_root(repo_root) / "INDEX.md", "当前状态", status)


def load_runtime_task_status(task_dir: Path) -> str | None:
    return parse_markdown_field(task_dir / "task.md", "当前状态")


def save_runtime_task_status(task_dir: Path, status: str) -> None:
    replace_markdown_field(task_dir / "task.md", "当前状态", status)


def load_runtime_contract(repo_root: Path) -> dict[str, Any]:
    return load_doc_card(workflow_root(repo_root) / "runtime-contract.md")


def find_knowledge_feature_dirs(repo_root: Path) -> list[Path]:
    root = knowledge_features_root(repo_root)
    if not root.exists():
        return []
    result: list[Path] = []
    for child in sorted(root.iterdir()):
        index_path = child / "INDEX.md"
        if not child.is_dir() or not index_path.exists():
            continue
        try:
            card = load_doc_card(index_path)
        except Exception:
            continue
        if card.get("entity") == "knowledge_feature":
            result.append(child)
    return result


def find_runtime_task_dirs(repo_root: Path) -> list[Path]:
    root = runtime_tasks_root(repo_root)
    if not root.exists():
        return []
    result: list[Path] = []
    for child in sorted(root.iterdir()):
        task_path = child / "task.md"
        if not child.is_dir() or not task_path.exists():
            continue
        try:
            card = load_doc_card(task_path)
        except Exception:
            continue
        if card.get("entity") == "runtime_task":
            result.append(child)
    return result


def find_component_doc(repo_root: Path, component_id: str) -> Path | None:
    for path in sorted(components_root(repo_root).glob("*.md")):
        if path.stem == component_id or path.stem.startswith(f"{component_id}-"):
            return path
    return None


def unique_docs(items: list[dict[str, str]]) -> list[dict[str, str]]:
    seen: OrderedDict[str, dict[str, str]] = OrderedDict()
    for item in items:
        seen[item["path"]] = item
    return list(seen.values())


def nested_get(data: dict[str, Any], dotted_path: str) -> Any:
    current: Any = data
    for part in dotted_path.split("."):
        if not isinstance(current, dict) or part not in current:
            return None
        current = current[part]
    return current


def requirement_exists(repo_root: Path, card: dict[str, Any], requirement: str) -> bool:
    value = nested_get(card, requirement)
    if value is None:
        return False
    if isinstance(value, str):
        if requirement.startswith(("paths.", "artifacts.")):
            return bool(value) and resolve_repo_path(repo_root, value).exists()
        return value.strip() != ""
    if isinstance(value, (list, tuple, set, dict)):
        return bool(value)
    return bool(value)


def status_flow_from_contract(contract: dict[str, Any], entity: str) -> list[str]:
    entity_rule = contract["entities"][entity]
    linear_flow = entity_rule.get("linear_flow")
    if isinstance(linear_flow, list):
        return [str(item) for item in linear_flow]
    transitions = entity_rule.get("transitions", [])
    if not transitions:
        return []
    ordered = [str(transitions[0]["from"])]
    for transition in transitions:
        ordered.append(str(transition["to"]))
    return ordered


def status_rank(contract: dict[str, Any], entity: str, status: str) -> int:
    flow = status_flow_from_contract(contract, entity)
    return flow.index(status) if status in flow else -1


def markdown_has_placeholder(path: Path, tokens: list[str]) -> bool:
    text = read_text(path)
    return any(token in text for token in tokens)


def render_reading_pack(
    task_id: str,
    task_name: str,
    generated_at: str,
    events: list[str],
    required_docs: list[dict[str, str]],
    conditional_docs: list[dict[str, str]],
    targets: dict[str, Any],
) -> str:
    required_rows = "\n".join(
        [f"| {index:02d} | `{item['path']}` | {item['reason']} |" for index, item in enumerate(required_docs, start=1)]
    ) or "| 01 | - | - |"
    conditional_rows = "\n".join(
        [f"| {index:02d} | `{item['path']}` | {item['reason']} |" for index, item in enumerate(conditional_docs, start=1)]
    ) or "| 01 | - | 当前事件未命中新文档 |"
    modules = " / ".join(targets.get("modules", [])) or "无"
    features = " / ".join(targets.get("knowledge_features", [])) or "无"
    components = " / ".join(targets.get("components", [])) or "无"
    event_text = " / ".join(events)
    return f"""# {task_id} Reading Pack

- 文档类型：阅读包
- 阅读级别：参考阅读
- 更新策略：实时更新
- 责任角色：Coordinator / Agent
- 最后更新：{generated_at[:10]}

## 01. 生成信息

- 任务 ID：{task_id}
- 任务名称：{task_name}
- 触发事件：{event_text}
- 生成时间：{generated_at}

## 02. 固定必读

| 序号 | 文档 | 原因 |
|------|------|------|
{required_rows}

## 03. 事件命中文档

| 序号 | 文档 | 原因 |
|------|------|------|
{conditional_rows}

## 04. 目标快照

- 模块：{modules}
- 知识 Feature：{features}
- 组件：{components}

## 05. 阅读备注

- 先完成固定必读，再按事件继续展开
- 若阅读后仍存在关键不确定项，必须进入 `clarifying`
"""


def format_table(rows: list[list[str]], header: list[str]) -> str:
    lines = [
        "| " + " | ".join(header) + " |",
        "|" + "|".join(["-" * len(col) if len(col) > 2 else "---" for col in header]) + "|",
    ]
    for row in rows:
        lines.append("| " + " | ".join(row) + " |")
    return "\n".join(lines)
