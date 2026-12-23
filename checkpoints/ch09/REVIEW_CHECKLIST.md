# Review checklist

Use this list before you commit a change, whether you or Claude Code wrote it.

1. **Scope.** The diff changes only the files the task or spec names. If it changes more, ask why.
2. **Spec.** Each acceptance check in the spec has a test, and the test passes.
3. **Tests.** `python -m pytest -q` shows every test passing. No test was deleted or skipped to make it pass.
4. **Names.** New functions and fields use the names the spec uses.
5. **Data.** Nothing changes `data/tickets.json` unless the spec asks for it.
6. **Secrets.** The diff holds no key, password, token or `.env` file.
7. **Readable.** You can explain every changed line to a teammate. If you can't, ask Claude Code to explain it first.
8. **Undo.** You know how to undo the change: `git restore .` before a commit, or `git revert` after one.
