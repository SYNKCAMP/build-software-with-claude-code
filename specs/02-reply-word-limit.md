# Spec 02: Reply word limit

## Goal

Some replies are too long to read on a phone. Ananya wants a word limit on every drafted reply.

## Rules

1. `app/config.py` has a setting `REPLY_WORD_LIMIT`, set to `20`.
2. `draft_reply` never returns more words than `REPLY_WORD_LIMIT`.
3. When a reply is too long, the app cuts it at the end of the last full sentence that fits. It never cuts inside a sentence.
4. The ticket ID always stays in the reply.

## Acceptance checks

1. With `REPLY_WORD_LIMIT = 20`, no reply for the 12 sample tickets has more than 20 words. Today the GH-1045 reply has 23.
2. With `REPLY_WORD_LIMIT = 12`, the reply for GH-1045 ends with a full stop and still holds "GH-1045". Every sentence in it is a whole sentence from the full reply.
3. A reply that is already short enough doesn't change.
4. Every new test passes, and no test that passed before fails. (The 2 tests that fail in the starter kit stay failing until chapter 11.)

## Out of scope

- Different limits for different offices.
