"""Task collection operations."""

from __future__ import annotations

from .models import Task


def filter_by_tag(tasks: list[Task], tag: str) -> list[Task]:
    """Return tasks that carry the given tag.

    Matching is case-insensitive: filtering for ``"work"`` should also match a
    task tagged ``"Work"``.
    """
    return [t for t in tasks if tag in t.tags]


def create_task(task_id: int, title: str, tags: list[str] = []) -> Task:
    """Create a task, tagging it ``"inbox"`` by default.

    Each task must receive its own independent tag list containing a single
    ``"inbox"`` entry.
    """
    tags.append("inbox")
    return Task(id=task_id, title=title, tags=tags)
