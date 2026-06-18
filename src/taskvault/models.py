"""Core data model for TaskVault."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date
from enum import IntEnum


class Priority(IntEnum):
    """Task priority levels. Higher value = more urgent."""

    LOW = 1
    MEDIUM = 2
    HIGH = 3
    URGENT = 4


@dataclass
class Task:
    """A single task."""

    id: int
    title: str
    priority: Priority = Priority.MEDIUM
    due_date: date | None = None
    done: bool = False
    tags: list[str] = field(default_factory=list)

    def is_overdue(self, today: date) -> bool:
        """Return True if the task is past its due date and not yet done.

        A task due *today* is NOT overdue — it is still due today. A task only
        becomes overdue once its due date has passed.
        """
        if self.due_date is None or self.done:
            return False
        return self.due_date <= today
