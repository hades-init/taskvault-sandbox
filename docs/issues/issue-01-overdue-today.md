# Tasks due today are shown as overdue

## Description
When a task's due date is *today*, the app marks it as overdue. A task due today should
still count as "due today", not overdue — it only becomes overdue once the due date has
passed.

## Steps to reproduce
1. Create a task with `due_date` set to today's date.
2. Check `task.is_overdue(today)`.

## Expected
`False` — the task is due today, not overdue.

## Actual
`True`.
