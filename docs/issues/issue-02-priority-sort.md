# Task list is sorted from least to most urgent

## Description
Sorting a list of tasks by priority puts LOW-priority tasks at the top and URGENT ones at
the bottom. We expect the most urgent tasks first.

## Steps to reproduce
1. Build tasks with priorities LOW, URGENT, MEDIUM.
2. Call `sort_by_priority(tasks)`.

## Expected
Order: URGENT, MEDIUM, LOW.

## Actual
Order: LOW, MEDIUM, URGENT.
