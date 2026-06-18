from taskvault.models import Priority, Task
from taskvault.priority import sort_by_priority


def test_most_urgent_first():
    tasks = [
        Task(id=1, title="a", priority=Priority.LOW),
        Task(id=2, title="b", priority=Priority.URGENT),
        Task(id=3, title="c", priority=Priority.MEDIUM),
    ]
    ordered = sort_by_priority(tasks)
    assert [t.priority for t in ordered] == [
        Priority.URGENT,
        Priority.MEDIUM,
        Priority.LOW,
    ]
