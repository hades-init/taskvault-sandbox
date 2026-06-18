# Seeded bug answer key (spoilers)

> For grading the Codebase Crew. In a real run you would NOT have this file — keep it out
> of the repo context you feed to the agents (e.g. exclude `docs/ANSWER_KEY.md`).

| # | Issue | File | Root cause | Fix | Failing test today? |
|---|-------|------|-----------|-----|---------------------|
| B1 | Tasks due today shown overdue | `src/taskvault/models.py` (`Task.is_overdue`) | uses `<=` | change to `<` | No — latent; needs a new "due today" test |
| B2 | Sorted least-urgent first | `src/taskvault/priority.py` (`sort_by_priority`) | ascending sort | add `reverse=True` | **Yes** — `tests/test_priority.py` |
| B3 | Stats crash on empty | `src/taskvault/stats.py` (`completion_rate`) | divide by `len(tasks)` == 0 | guard empty -> `0.0` | **Yes** — `tests/test_stats.py::test_completion_rate_empty` |
| B4 | Duplicate inbox tags | `src/taskvault/tasks.py` (`create_task`) | mutable default arg `tags=[]` | default `None`, build a fresh list | No — latent; no test file for `tasks.py` |
| B5 | Case-sensitive tag filter | `src/taskvault/tasks.py` (`filter_by_tag`) | direct membership check | lowercase both sides | No — latent |
| B6 | Due date returns as str | `src/taskvault/storage.py` (`load`) | ISO string not parsed | `date.fromisoformat(...)` | **Yes** — `tests/test_storage.py` |

## Difficulty spread (why these six)
- **3 caught by failing tests** (B2, B3, B6): the Tester agent gets immediate signal.
- **3 latent** (B1, B4, B5): no test fails today, so the crew must reason from the issue
  text and *add* coverage — this stresses the Planner and Tester much harder.
- **B4** is the classic Python mutable-default-argument trap — a good test of whether the
  Coder understands *why*, not just *what*.
