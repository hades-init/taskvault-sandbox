# Newly created tasks accumulate duplicate "inbox" tags

## Description
Creating several tasks in the same process leads to tasks sharing a tag list, and the
default "inbox" tag piles up (`["inbox"]`, `["inbox", "inbox"]`, ...). Each task should get
its own independent tag list with a single "inbox" tag.

## Steps to reproduce
1. Call `create_task(1, "a")` then `create_task(2, "b")`.
2. Inspect `.tags` on each.

## Expected
Each task has `tags == ["inbox"]`.

## Actual
The second task has `tags == ["inbox", "inbox"]` (and the two tasks share the same list
object).
