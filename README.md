# TaskVault (sandbox)

A deliberately small task-manager library used as the **sandbox repository** for the
Codebase Crew multi-agent project. It contains a working app, a test suite, and a set of
**intentionally seeded bugs** described as issues under `docs/issues/`.

The goal: point the agent crew at these issues and watch it triage, plan, fix, test, and
open PRs.

## Layout
- `src/taskvault/` — the app (models, tasks, priority, stats, storage, cli)
- `tests/` — pytest suite (some tests currently fail **by design**)
- `docs/issues/` — seeded bug reports (feed these to the crew / create as GitHub issues)
- `docs/ANSWER_KEY.md` — the fixes (for **you** to grade the crew; keep the crew away from it)
- `scripts/seed_github_issues.sh` — push the seeded issues to GitHub via `gh`

## Quickstart
```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
pytest -q          # expect failures — those are the seeded bugs
```

## Seeded bugs
6 bugs across the modules, ranging from "a test already fails" to "no test catches it yet
(the crew must add coverage)". See `docs/ANSWER_KEY.md`.
