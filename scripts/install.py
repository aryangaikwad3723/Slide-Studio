#!/usr/bin/env python3
"""Cross-platform installer for slide-studio skill."""

from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path

SKILL_NAME = "slide-studio"
COPY_ITEMS = ("SKILL.md", "README.md", "references", "templates", "adapters", "examples", "scaffolds", "scripts")

TARGET_DIRS = {
    "claude": Path.home() / ".claude" / "skills" / SKILL_NAME,
    "antigravity": Path.home() / ".gemini" / "config" / "skills" / SKILL_NAME,
    "gemini": Path.home() / ".gemini" / "skills" / SKILL_NAME,
    "codex": Path.home() / ".codex" / "skills" / SKILL_NAME,
    "agents": Path.home() / ".agents" / "skills" / SKILL_NAME,
    "cursor": Path.home() / ".cursor" / "skills" / SKILL_NAME,
}


def install_to(dest: Path, source_root: Path, dry_run: bool = False) -> None:
    """Copy portable skill package cleanly to destination (excluding __pycache__)."""
    if dry_run:
        print(f"[DRY-RUN] Would install {source_root} -> {dest}")
        return
    if dest.exists():
        shutil.rmtree(dest)
    dest.mkdir(parents=True, exist_ok=True)
    ignore = shutil.ignore_patterns("__pycache__", "*.pyc", ".DS_Store")
    for item in COPY_ITEMS:
        src = source_root / item
        if not src.exists():
            continue
        dst = dest / item
        if src.is_dir():
            shutil.copytree(src, dst, ignore=ignore)
        else:
            shutil.copy2(src, dst)
    print(f"Installed -> {dest}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Install slide-studio into LLM skill directories.")
    parser.add_argument(
        "--targets",
        nargs="+",
        choices=[*TARGET_DIRS.keys(), "all"],
        default=["agents"],
        help="Target CLI harness(es) or 'all' (default: agents -> ~/.agents/skills/).",
    )
    parser.add_argument("--dry-run", action="store_true", help="Print destinations without copying.")
    args = parser.parse_args(argv)

    source_root = Path(__file__).resolve().parent.parent
    selected = list(TARGET_DIRS.keys()) if "all" in args.targets else args.targets
    for key in selected:
        install_to(TARGET_DIRS[key], source_root, dry_run=args.dry_run)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
