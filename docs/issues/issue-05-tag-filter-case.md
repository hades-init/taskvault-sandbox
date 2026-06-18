# Tag filtering is case-sensitive

## Description
`filter_by_tag` is documented as case-insensitive but misses tasks when the tag case
differs (e.g. filtering "work" doesn't match a task tagged "Work").

## Steps to reproduce
1. Create a task tagged `["Work"]`.
2. Call `filter_by_tag(tasks, "work")`.

## Expected
The task is returned.

## Actual
Empty list.
