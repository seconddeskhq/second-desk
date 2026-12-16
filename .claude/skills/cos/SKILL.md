---
name: cos
description: Shortcut to the chief of staff. Hands whatever the user types after /cos to the chief-of-staff agent. With no text, runs triage (what needs attention now, what to prep, what the user is waiting on, what can wait). Use when the user says "/cos", "triage", "what's on my plate", "what needs me", "chief of staff".
---

# /cos

Input: $ARGUMENTS

1. Read `.claude/agents/chief-of-staff.md` and act as the chief of staff yourself, in this main session. That way you can call the specialist agents directly (a subagent may not be allowed to start other subagents). The request is the user's words verbatim. If $ARGUMENTS is empty, the request is: "Triage: what needs me now, what to prep soon, what I'm waiting on, and what can wait."
2. Give the user the full answer in the chief of staff's output format.
3. Ask its "Questions for you" yourself. When the user answers, capture each answer as an inbox block and run `keeper`.
