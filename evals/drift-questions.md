# Drift check: known-answer questions

Used by the weekly drift-check routine (`routines/drift-check.md`). Each row is a question whose answer you know today, where the reference says it, and the outside source that settles it.

Rules:
- Only the drift-check run edits this file. It updates Expected and As-of when the source and the reference both moved, retires rows past "Retire after", and adds replacements so the set stays at about 20.
- Mix stable rows (owners, rules, recurring dates) with volatile ones (this month's deadlines, current status). Give volatile rows a retire date.
- "ref-only" means the source is your own word in the reference, so the run only checks that the reference agrees with itself.
- Good questions are ones a draft would get wrong if the fact went stale.

The demo rows below use Northwind Ops. Replace them with your own.

| # | Question | Expected (as of) | Reference location | Source to verify | Retire after |
|---|---|---|---|---|---|
| 1 | When is the weekly update due, and to whom? | Dana Ruiz, Fridays by 4 PM (2026-11-19) | people.md; deadlines.md | ref-only | |
| 2 | When is the Brightline renewal recommendation due? | Dec 11, to Dana (2026-11-19) | priorities.md; deadlines.md | ref-only (you, 2026-11-13, chat) | 2026-12-11 |
| 3 | Who owns the budget tracker? | Sam Okafor, Finance Manager (2026-11-19) | people.md | Mail: Sam's signature | |
| 4 | When are vendor cost changes due to Finance each month? | The 25th (2026-11-19) | deadlines.md | Mail: "Monthly close inputs" | |
| 5 | Who is the main contact at Brightline? | Marcus Lee, account manager (2026-11-19) | people.md | Mail: latest from Brightline | |
| 6 | When is the Q4 ops review deck due? | Dec 18, leadership meeting (2026-11-19) | priorities.md; deadlines.md | Calendar: "Leadership meeting" | 2026-12-18 |
| 7 | Is there a full vendor RFP this year? | No; shortlist of Brightline plus one alternative (Dana, 2026-11-13) | decisions.md | ref-only | |
| 8 | Do drafts use "vendor" or "supplier"? | "vendor" (2026-11-19) | writing.md | ref-only | |
