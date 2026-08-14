#!/usr/bin/env python3
"""Validate the minimal structure of an Agentic Change Ledger directory.

This intentionally avoids external dependencies so it can run in fresh repos.
It performs structural checks and YAML parsing when PyYAML is available.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

REQUIRED_CHANGE_FILES = [
    "change.yaml",
    "proposal.md",
    "spec.md",
    "waveplan.md",
    "context.lock.json",
    "decisions.md",
    "risks.md",
    "evidence.md",
]

REQUIRED_TASK_FILES = [
    "task.yaml",
    "prompt.md",
    "context.md",
    "output.md",
    "evidence.md",
    "review.md",
]


def load_yaml(path: Path) -> Any:
    try:
        import yaml  # type: ignore
    except Exception:
        # Dependency-free fallback: ensure file is non-empty.
        text = path.read_text(encoding="utf-8").strip()
        if not text:
            raise ValueError(f"{path} is empty")
        return {}
    with path.open("r", encoding="utf-8") as fh:
        return yaml.safe_load(fh)


def fail(message: str) -> None:
    print(f"FAIL: {message}")
    raise SystemExit(1)


def require_file(path: Path) -> None:
    if not path.is_file():
        fail(f"missing file: {path}")


def validate_change(root: Path) -> None:
    if not root.is_dir():
        fail(f"not a directory: {root}")

    for rel in REQUIRED_CHANGE_FILES:
        require_file(root / rel)

    change = load_yaml(root / "change.yaml")
    if isinstance(change, dict):
        for key in ["id", "title", "status", "acceptance", "waves", "tasks"]:
            if key not in change:
                fail(f"change.yaml missing key: {key}")

    context = json.loads((root / "context.lock.json").read_text(encoding="utf-8"))
    for key in ["change_id", "repo", "base_branch", "base_commit", "constraints"]:
        if key not in context:
            fail(f"context.lock.json missing key: {key}")

    tasks_dir = root / "tasks"
    if not tasks_dir.is_dir():
        fail(f"missing tasks directory: {tasks_dir}")

    task_dirs = [p for p in tasks_dir.iterdir() if p.is_dir() and not p.name.startswith(".")]
    if not task_dirs:
        fail("no task directories found")

    for task_dir in task_dirs:
        for rel in REQUIRED_TASK_FILES:
            require_file(task_dir / rel)
        task = load_yaml(task_dir / "task.yaml")
        if isinstance(task, dict):
            for key in ["id", "title", "status", "requirements", "acceptance", "scope", "verification", "merge_policy"]:
                if key not in task:
                    fail(f"{task_dir / 'task.yaml'} missing key: {key}")

    waves_dir = root / "waves"
    if not waves_dir.is_dir():
        fail(f"missing waves directory: {waves_dir}")
    if not list(waves_dir.glob("*.yaml")):
        fail("no wave yaml files found")

    print(f"PASS: {root}")


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print("usage: validate-ledger.py <change-dir>", file=sys.stderr)
        return 2
    validate_change(Path(argv[1]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
