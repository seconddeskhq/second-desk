---
name: deadlines
description: Deadline view. Lists what's due in the next 30 days (or the window the user names) from the reference, cross-checked against mail and calendar, with status evidence, missing inputs and proposed prep dates. Use when the user says "/deadlines", "what's due", "deadlines this month", "what's coming up".
---

# /deadlines

Input: $ARGUMENTS (window; default next 30 days).

1. Read `reference/deadlines.md`, `reference/priorities.md` and any DETAIL file with dated items.
2. For each item in the window, check its status with `intake` (read-only): is there a sent version, a draft, a thread or a calendar hold? Has the date moved (look for newer mail)?
3. For each open item, propose a prep date by working backward: who has to review it, and how long the user's past items like it took (check `outputs/drafts/registry.md`).
4. Output a table, soonest first: date, item, owner, status (with evidence), missing inputs, proposed prep start. Then list conflicts, such as two big items in the same week, or a date that differs between sources.
5. New or changed dates go to `changes/inbox.md`; then run `keeper`.
