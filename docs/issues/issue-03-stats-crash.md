# `taskvault stats` crashes when there are no tasks

## Description
Running the stats command against an empty task file raises `ZeroDivisionError` instead of
reporting 0%.

## Steps to reproduce
1. Create an empty task file (`[]`).
2. Run `taskvault --file tasks.json stats`.

## Expected
`Completion rate: 0%`.

## Actual
Traceback ending in `ZeroDivisionError: division by zero`.
