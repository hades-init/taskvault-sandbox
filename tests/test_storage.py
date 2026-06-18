from datetime import date

from taskvault.models import Priority, Task
from taskvault.storage import load, save


def test_round_trip_preserves_due_date(tmp_path):
    path = tmp_path / "tasks.json"
    original = [
        Task(id=1, title="a", priority=Priority.HIGH, due_date=date(2026, 6, 18))
    ]
    save(original, path)
    loaded = load(path)
    assert loaded[0].due_date == date(2026, 6, 18)
    assert loaded[0].priority is Priority.HIGH
