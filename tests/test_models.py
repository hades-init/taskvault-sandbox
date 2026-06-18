from datetime import date

from taskvault.models import Priority, Task


def test_task_defaults():
    t = Task(id=1, title="write spec")
    assert t.priority is Priority.MEDIUM
    assert t.done is False
    assert t.tags == []


def test_overdue_past_due():
    t = Task(id=1, title="x", due_date=date(2020, 1, 1))
    assert t.is_overdue(date(2026, 1, 1)) is True


def test_not_overdue_future():
    t = Task(id=1, title="x", due_date=date(2030, 1, 1))
    assert t.is_overdue(date(2026, 1, 1)) is False
