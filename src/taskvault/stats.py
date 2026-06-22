"""Aggregate statistics over a task list."""

from __future__ import annotations

from .models import Task


def completion_rate(tasks: list[Task]) -> float:
    """Fraction of tasks completed, in ``[0.0, 1.0]``. An empty list is ``0.0``."""
    done = sum(1 for t in tasks if t.done)
    if not tasks:
        return 0.0
    return done / len(tasks)


def count_by_priority(tasks: list[Task]) -> dict[str, int]:
    """Count tasks grouped by priority name."""
    counts: dict[str, int] = {}
    for t in tasks:
        counts[t.priority.name] = counts.get(t.priority.name, 0) + 1
    return counts
