# Spec 03: Duplicate ticket check

## Goal

Students sometimes send the same request twice. Ananya wants the app to spot a repeat and link it to the first ticket.

## Rules

1. A new ticket is a duplicate when an earlier ticket has the same student name and goes to the same office, and was created 7 days or fewer before it.
2. A closed ticket never counts as the earlier ticket.
3. A duplicate ticket gets `duplicate_of`, set to the ID of the earliest matching ticket. Other tickets have `duplicate_of` set to `None`.
4. `python -m app.cli show GH-1046` prints "Duplicate of GH-1041" on its own line.

## Acceptance checks

1. GH-1046 has `duplicate_of == "GH-1041"`.
2. GH-1041 has `duplicate_of` set to `None`.
3. A ticket from the same student to the same office 8 days later isn't a duplicate.
4. A ticket that matches only a closed ticket isn't a duplicate.
5. Every test in `tests/` passes.

## Out of scope

- Merging the two tickets.
- Finding repeats from different students.
