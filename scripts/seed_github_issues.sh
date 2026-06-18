#!/usr/bin/env bash
# Create the seeded sandbox issues in the current GitHub repo using the gh CLI.
#
# Prereqs:
#   - gh installed and authenticated (`gh auth login`)
#   - run from anywhere inside the repo
#
# Usage:
#   ./scripts/seed_github_issues.sh
set -euo pipefail

DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/../docs/issues" && pwd)"

FILES=(
  "issue-01-overdue-today.md"
  "issue-02-priority-sort.md"
  "issue-03-stats-crash.md"
  "issue-04-duplicate-inbox-tag.md"
  "issue-05-tag-filter-case.md"
  "issue-06-duedate-string.md"
)

for f in "${FILES[@]}"; do
  title="$(head -n 1 "$DIR/$f" | sed 's/^# //')"
  body="$(tail -n +2 "$DIR/$f")"
  echo "Creating issue: $title"
  gh issue create --title "$title" --body "$body"
done
