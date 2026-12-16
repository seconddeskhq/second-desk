---
name: remember
description: Save a fact, decision, deadline, preference or correction to the working reference. Use when the user says "remember that...", "note that...", "/remember", corrects something you got wrong, answers an open question, or shares work context (who owns what, a deadline, a decision) that future sessions will need.
---

# /remember: get a fact into the reference

Input: $ARGUMENTS (the fact, or empty; if empty, use what the user just told you).

1. Turn it into one or more facts in reference format (see `reference/00-index.md`): one bullet each, tagged [C] if the user said it or you read it in a primary source, [A] if you're inferring. `src:` = "you, <YYYY-MM-DD>, chat" or the email, file or meeting it came from.
2. Pick the target file (people, priorities, decisions, deadlines, writing, open-questions, or a DETAIL file).
3. Append one block per fact to `changes/inbox.md`, using the format at the top of that file, with `Status: PENDING`. Do not edit `reference/` yourself.
4. Run the `keeper` agent: "Process the PENDING blocks in changes/inbox.md." If the session is about to end or the user is busy, run it in the background.
5. Tell the user in one line what was saved and where.

Don't save: one-off chatter, anything the user marks private, or things already in the reference unchanged.
