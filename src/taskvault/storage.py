"""JSON persistence for tasks."""

from __future__ import annotations

import json
from datetime import date
from pathlib import Path

from .models import Priority, Task


def save(tasks: list[Task], path: Path) -> None:
    """Write tasks to a JSON file."""
    data = [
        {
            "id": t.id,
            "title": t.title,
            "priority": int(t.priority),
            "due_date": t.due_date.isoformat() if t.due_date else None,
            "done": t.done,
            "tags": t.tags,
        }
        for t in tasks
    ]
    path.write_text(json.dumps(data, indent=2))


def load(path: Path) -> list[Task]:
    """Read tasks from a JSON file."""
    raw = json.loads(path.read_text())
    tasks: list[Task] = []
    for d in raw:
        tasks.append(
            Task(
                id=d["id"],
                title=d["title"],
                priority=Priority(d["priority"]),
                due_date=date.fromisoformat(d["due_date"]) if d["due_date"] is not None else None,
                done=d["done"],
                tags=d["tags"],
            )
        )
    return tasks
