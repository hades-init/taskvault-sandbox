"""Priority-based ordering."""

from __future__ import annotations

from .models import Task


def sort_by_priority(tasks: list[Task]) -> list[Task]:
    """Return tasks ordered most-urgent first (URGENT -> LOW)."""
    return sorted(tasks, key=lambda t: t.priority)
