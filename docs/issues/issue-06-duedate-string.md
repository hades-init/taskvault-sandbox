# Due dates become strings after saving and loading

## Description
After `save()` then `load()`, `task.due_date` is a string (e.g. `"2026-06-18"`) instead of
a `date` object. This breaks `is_overdue()` and any date comparison.

## Steps to reproduce
1. Save a task with a `due_date`.
2. Load it back and check `type(task.due_date)`.

## Expected
`datetime.date`.

## Actual
`str`.
