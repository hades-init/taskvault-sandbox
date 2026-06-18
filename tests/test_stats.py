from taskvault.models import Task
from taskvault.stats import completion_rate


def test_completion_rate_half():
    tasks = [
        Task(id=1, title="a", done=True),
        Task(id=2, title="b", done=False),
    ]
    assert completion_rate(tasks) == 0.5


def test_completion_rate_empty():
    assert completion_rate([]) == 0.0
