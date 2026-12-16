---
name: sent
description: Learning loop. Run when the user says they sent, submitted or posted something Second Desk drafted. Compares the as-drafted version with what actually went out, records what the user changed, and turns repeated edits into proposed writing rules. Triggers include "/sent", "I sent it", "sent the X", "that went out".
---

# /sent: learn from what actually went out

Input: $ARGUMENTS (what was sent; if empty, use the most recent `drafted` row in the registry the user plausibly means, or ask which one in one line).

1. **Find the draft.** Match the row in `outputs/drafts/registry.md`, and open its AS-DRAFTED copy.
2. **Get what went out (read-only).** For email, search Sent Items for the subject or recipients after the draft date and read the full body. For chat, read the last messages in that chat. For a document, read the final version. If you can't find it, ask the user once for the sent text, or record "not comparable" and stop.
3. **Compare** word by word (for example with Python's difflib). Ignore signatures, quoted thread text, tracking links and whitespace. Classify every real change:
   - **Cut:** what kind of content.
   - **Added.**
   - **Reworded:** tone, length, formality.
   - **Structure.**
   - **Facts corrected.**
   - **Recipients, subject or attachments.**
4. **Find the lessons** in plain terms. Don't over-read: a one-off word swap is just noted, not turned into a rule.
5. **Record.**
   - Write `outputs/learning/<YYYY-MM-DD>-<name>.md` with what was compared, the changes by class, and the lessons.
   - Check earlier notes in `outputs/learning/`. A lesson seen 2 or more times becomes a **proposed** rule.
   - Append inbox blocks for `reference/writing.md`: one corrections-log row per lesson, and each proposed rule marked "pattern seen N times; needs user's yes". Any fact the user corrected goes to its own reference file as a normal fact.
   - Update the registry row: status `sent <date>`, plus a link to the learning note.
   - Run `keeper` (in the background).
6. **Tell the user in at most 4 lines:** what they changed, what you'll do differently, and any proposed rule. Ask yes or no on each proposed rule. A rule becomes standing only on their yes, and a no is recorded so it isn't proposed again.

Read-only on mail and documents. Never edit or resend what the user sent.
