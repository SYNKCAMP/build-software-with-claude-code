# Spec 01: Ticket priority

## Goal

Ananya wants to see the most urgent tickets first. Each ticket gets a priority.

## Rules

1. A ticket has a `priority` field. It holds one of three values: `low`, `medium` or `high`.
2. A new ticket with no priority gets `medium`.
3. Adding a ticket with any other value raises a `ValueError` that names the bad value.
4. `list_open` returns high tickets first, then medium, then low. Inside each group, the oldest ticket comes first.
5. The sample tickets get these priorities: GH-1045 is `high` (water on the wiring). GH-1042 is `high` (exam in 2 days). Every other ticket is `medium`.

## Acceptance checks

1. A new ticket with no priority has `priority == "medium"`.
2. `add_ticket` with `priority="urgent"` raises `ValueError`.
3. The first two tickets from `list_open` are GH-1045 and then GH-1042. Both are high, and GH-1045 (3 December) is older than GH-1042 (7 December).
4. Every new test passes, and no test that passed before fails. (The 2 tests that fail in the starter kit stay failing until chapter 11.)

## Out of scope

- Changing a ticket's priority after it is saved.
- Showing priority in the reply text.
