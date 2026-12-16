---
name: weekly-update
description: Draft the user's weekly update to their manager from this week's sent mail, chat, calendar and the reference. Draft only; never sends. Use when the user says "/weekly-update", "draft my weekly update", "status update for my boss", "what did I do this week".
---

# /weekly-update

Input: $ARGUMENTS (anything to include or leave out; the week defaults to this one).

1. **Format.** Read `reference/writing.md` and the manager's entry in `reference/people.md`: the format, the day it's due and their preferences. If there's an approved example of a past update, match it exactly.
2. **Gather** what the user *did* this week: shipped, decided, sent, met, unblocked.
   - With a connector: call `intake` (read-only) for the user's sent mail, chat messages and meetings this week.
   - Always also use: `outputs/drafts/registry.md` rows sent this week, `changes/log.md` entries this week, and the reference.
   - If that still leaves fewer than 3 real items, ask the user one question before drafting: "What were the 3 to 5 main things you got done this week?" Don't hand over a skeleton.
   - Leave out logistics that aren't real work (scheduling, forwarding).
3. **Priorities for next week:** from `reference/priorities.md` and `reference/deadlines.md` (the next 7 to 10 days), plus anything new from intake.
4. **Draft** with `writer`. Default order, unless the reference says otherwise: decisions or help needed from the manager first (if any), then short "what I did" bullets, then next week's priorities. Use the user's voice and no filler.
5. **Check** with `qa` (facts, dates, credit: never claim others' work).
6. **Hand over** on the channel the reference says the manager uses (email or chat; check `decisions.md` for changes): stage it unsent with `drop-draft`, save the AS-DRAFTED copy, and add a registry row. Show the user the text.
