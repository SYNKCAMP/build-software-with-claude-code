# Plan: Spec 01, ticket priority

## Context
Ananya wants the most urgent tickets first (`specs/01-priority.md`). Tickets get a `priority` of `low`, `medium` or `high`, and `list_open` sorts by it.

Baseline (`.venv/bin/python -m pytest -q`): 8 pass, 2 fail on purpose (`test_reply_starts_with_first_name`, `test_it_account_goes_to_it_desk`). Leave those failing.

## Files to change

### 1. `app/tickets.py` (all the behaviour lives here)
- `create_tables`: add `priority TEXT NOT NULL DEFAULT 'medium'`. (Rule 1)
- Add `PRIORITIES = ("high", "medium", "low")` and `SAMPLE_PRIORITIES = {"GH-1045": "high", "GH-1042": "high"}`.
- `add_ticket`: `priority = ticket.get("priority", "medium")`; if it is not in `PRIORITIES`, raise `ValueError(f"Unknown priority: {priority!r}")`; include it in the INSERT. (Rules 2, 3)
- `load_sample`: pass each ticket to `add_ticket` with its priority from `SAMPLE_PRIORITIES` (default `medium`). This is needed because `data/tickets.json` must not be edited. (Rule 5)
- `list_open`: `ORDER BY CASE priority WHEN 'high' THEN 0 WHEN 'medium' THEN 1 ELSE 2 END, created, id`, and update the docstring. A plain `ORDER BY priority` would sort alphabetically, which is wrong. (Rule 4)

`app/tickets.py` is not named in your request, and CLAUDE.md says to ask first. Approving this plan counts as your permission.

### 2. `tests/test_priority.py` (new)
Three tests, one for each code check. Uses the `conn` fixture from `tests/conftest.py`.
- A new ticket with no priority has `medium`. (Check 1)
- A ticket with `priority="urgent"` raises `ValueError`, and the message contains `urgent`. (Check 2)
- The first two IDs from `list_open` are `GH-1045`, `GH-1042`. (Check 3)

Check 4 is the test run itself (see Verification).

## Not changed
- `data/tickets.json`: never edited.
- `app/cli.py`, `app/replies.py`: showing priority in replies is out of scope, and the spec does not ask for it in the list.
- `mcp_server/tickets_server.py`: returns the whole row, so `priority` and the new order appear without a code change.

## One manual step: the old database
`data/helpdesk.db` already exists without a `priority` column, and `CREATE TABLE IF NOT EXISTS` will not add it. After the change, listing tickets from the old database would fail with `no such column: priority`.

You delete it yourself, since `rm` is denied to me: `! rm data/helpdesk.db`. The next run rebuilds it from the sample data. It holds 12 rows with the sample IDs, and any change made to them locally (such as a closed status) would be lost. `checkpoint.py` handles old databases the same way. No migration code is added, as the spec does not ask for it.

## Verification
1. `.venv/bin/python -m pytest -q`: all new tests pass, and only the same 2 old tests fail. (Check 4)
2. After deleting the database: `.venv/bin/python -m app.cli list` shows GH-1045, then GH-1042, at the top.
3. `git status` shows only `app/tickets.py` and `tests/test_priority.py`.

One commit for the task, only if you ask for it.
