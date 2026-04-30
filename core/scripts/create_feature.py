from __future__ import annotations

import argparse
import subprocess
import sys

from common import (
    feature_dir_name,
    knowledge_features_root,
    now_date,
    project_os_root,
    render_card_block,
    repo_root_from,
    slugify,
    write_text,
)


def build_index(card: dict, name: str, modules: list[str], components: list[str]) -> str:
    components_lines = "\n".join([f"- 关联组件：`../../components/{component}.md`" for component in components]) or "- 关联组件：无"
    capability_text = " / ".join(modules)
    return f"""# {card['id']} {name}

- 文档类型：知识 Feature 索引
- 阅读级别：条件必读
- 更新策略：受控更新
- 可修改区域：Feature Card、概述、强关联导航、回写记录
- 禁止修改：标题结构
- 责任角色：Knowledge Agent
- 最后更新：{card['last_updated']}

## 01. Feature Card

{render_card_block(card)}

## 02. 能力概述

该知识 Feature 记录“{name}”相关的稳定事实，包括能力边界、设计要点、约束和关键变更记录。

## 03. 向下入口

01. `overview.md`
02. `design.md`
03. `constraints.md`
04. `change-log.md`

## 04. 强关联导航

- 关联架构：`../../architecture/module-map.md`
- 关联能力标签：{capability_text}
{components_lines}
- 关联运行时任务：`../../../runtime/tasks/INDEX.md`
"""


def build_overview(name: str, modules: list[str]) -> str:
    return f"""# {name} 概述

- 文档类型：知识 Feature
- 阅读级别：条件必读
- 更新策略：受控更新
- 责任角色：Knowledge Agent
- 最后更新：{now_date()}

## 01. 定位

- 该知识 Feature 用于承载 {name} 的长期能力说明
- 当前涉及能力标签：{' / '.join(modules)}

## 02. 边界

- 仅保存稳定事实
- 不承载运行中的任务流转
"""


def build_design(name: str) -> str:
    return f"""# {name} 设计要点

- 文档类型：知识 Feature
- 阅读级别：条件必读
- 更新策略：受控更新
- 责任角色：Knowledge Agent / Architect
- 最后更新：{now_date()}

## 01. 设计要点

- 初始知识 Feature 已创建
- 后续由运行时任务完成验证后回写稳定设计
"""


def build_constraints(name: str) -> str:
    return f"""# {name} 约束

- 文档类型：知识 Feature
- 阅读级别：条件必读
- 更新策略：受控更新
- 责任角色：Knowledge Agent / Architect
- 最后更新：{now_date()}

## 01. 约束

- 知识 Feature 只保存稳定结果
- 若任务改变能力边界，必须在关闭前回写架构知识
"""


def build_change_log() -> str:
    return f"""# 知识 Feature 变更记录

- 文档类型：知识 Feature
- 阅读级别：参考阅读
- 更新策略：受控更新
- 责任角色：Knowledge Agent
- 最后更新：{now_date()}

## 01. 变更记录

| 日期 | 来源运行时任务 | 内容 |
|------|----------------|------|
| {now_date()} | 初始创建 | 创建知识 Feature 骨架 |
"""


def main() -> int:
    parser = argparse.ArgumentParser(description="Create a knowledge feature skeleton.")
    parser.add_argument("--id", required=True)
    parser.add_argument("--name", required=True)
    parser.add_argument("--module", action="append", dest="modules", required=True)
    parser.add_argument("--component", action="append", dest="components", default=[])
    parser.add_argument("--slug")
    parser.add_argument("--owner", default="coordinator")
    args = parser.parse_args()

    repo_root = repo_root_from()
    slug = args.slug or slugify(args.name, "knowledge-feature")
    feature_dir = knowledge_features_root(repo_root) / feature_dir_name(args.id, slug)
    if feature_dir.exists():
        raise FileExistsError(f"feature dir already exists: {feature_dir}")

    card = {
        "entity": "knowledge_feature",
        "id": args.id,
        "name": args.name,
        "slug": slug,
        "owner": args.owner,
        "modules": args.modules,
        "components": args.components,
        "related_runtime_tasks": [],
        "paths": {
            "index": f"/project-os/knowledge-base/features/{feature_dir.name}/INDEX.md",
            "overview": f"/project-os/knowledge-base/features/{feature_dir.name}/overview.md",
            "design": f"/project-os/knowledge-base/features/{feature_dir.name}/design.md",
            "constraints": f"/project-os/knowledge-base/features/{feature_dir.name}/constraints.md",
            "change_log": f"/project-os/knowledge-base/features/{feature_dir.name}/change-log.md",
        },
        "last_updated": now_date(),
    }

    write_text(feature_dir / "INDEX.md", build_index(card, args.name, args.modules, args.components))
    write_text(feature_dir / "overview.md", build_overview(args.name, args.modules))
    write_text(feature_dir / "design.md", build_design(args.name))
    write_text(feature_dir / "constraints.md", build_constraints(args.name))
    write_text(feature_dir / "change-log.md", build_change_log())

    subprocess.run([sys.executable, str(project_os_root(repo_root) / "core" / "scripts" / "sync_indexes.py")], cwd=repo_root, check=True)
    subprocess.run([sys.executable, str(project_os_root(repo_root) / "core" / "scripts" / "validate_docs.py")], cwd=repo_root, check=True)

    print(f"Knowledge feature created: {feature_dir.relative_to(repo_root)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
