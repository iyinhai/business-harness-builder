#!/usr/bin/env python3
"""Create a starter business harness folder from bundled templates."""

from __future__ import annotations

import argparse
import shutil
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
TEMPLATES = ROOT / "templates"


def copy_templates(target: Path) -> None:
    target.mkdir(parents=True, exist_ok=True)
    for source in sorted(TEMPLATES.glob("*.md")):
        shutil.copy2(source, target / source.name)


def create_dirs(target: Path) -> None:
    for name in [
        "10_source_materials",
        "20_work_outputs",
        "30_templates",
        "40_reviews",
        "90_archive",
    ]:
        (target / name).mkdir(parents=True, exist_ok=True)


def customize_brief(target: Path, project_name: str, project_type: str) -> None:
    brief = target / "02_PROJECT_BRIEF.md"
    text = brief.read_text(encoding="utf-8")
    text = text.replace("## 项目名称\n\n", f"## 项目名称\n\n{project_name}\n\n")
    text = text.replace("## 当前阶段\n\n", "## 当前阶段\n\nG0 Intake complete 之前\n\n")
    text += f"\n## 项目类型\n\n{project_type}\n"
    brief.write_text(text, encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--name", required=True, help="Project name")
    parser.add_argument("--type", default="general", help="Project type")
    parser.add_argument("--output", default=".", help="Output directory")
    args = parser.parse_args()

    safe_name = "".join(ch if ch.isalnum() or ch in "-_." else "-" for ch in args.name).strip("-")
    target = Path(args.output).expanduser().resolve() / f"{safe_name}-harness"

    if target.exists() and any(target.iterdir()):
        raise SystemExit(f"Target already exists and is not empty: {target}")

    copy_templates(target)
    create_dirs(target)
    customize_brief(target, args.name, args.type)
    print(target)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
