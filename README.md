# Second Desk

**Free AI agents that keep up with your work, so you never have to brief them.**

Most of what decides a piece of work never makes it into a document. A deadline moves in a meeting, a budget number gets corrected in a chat, a vendor makes an offer on a call. When you ask a chat window for help, you have to remember all of that and paste it in.

Second Desk runs in Claude Code and keeps up as the work happens. It files your meetings, reads your mail and chat, and writes down every fact with where it came from and when it was last checked. When you ask for something, it already has the context. It drafts; you send.

Start with `GUIDE.md`. Most people are running in about 30 minutes.

## What's inside

| Path | What it is |
|---|---|
| `CLAUDE.md` | Session rules: read the reference first, route work, capture context, never send |
| `.claude/agents/` | `chief-of-staff` (manager) plus `intake`, `research`, `writer`, `qa`, `keeper` |
| `.claude/skills/` | `/cos`, `/weekly-update`, `drop-draft`, `file-transcript`, `/sent`, `/deadlines`, `/remember` |
| `routines/` | Copy-paste prompts for the weekday **morning brief** and the weekly **drift check** |
| `reference/` | Your working reference (demo company included): people, priorities, decisions, deadlines, writing, open questions |
| `changes/` | The inbox where agents propose changes, and the log of what keeper applied |
| `evals/drift-questions.md` | Questions with known answers that the drift check uses |
| `outputs/` | Drafts registry and AS-DRAFTED copies, learning notes, meeting transcripts, briefs, drift reports |
| `settings.example.json` | Optional guardrails: Claude Code asks before send and write tools run |

## How it works

```
mail / chat / calendar ──► intake ─┐
web, files, data ───────► research ─┼─► chief-of-staff ──► writer ──► qa ──► you (you send)
                                    │          │
           everything learned ──────┴──► changes/inbox ──► keeper ──► reference/
                                                                        ▲
     /sent compares what you sent with the draft ──► writing rules ─────┘
     weekly drift check verifies reference against sources ─────────────┘
```

## Requirements
- Claude Code on a Pro or Max plan (desktop app or terminal).
- A mail and calendar connector. It's built and tested with Microsoft 365 (Outlook, Teams, calendar, SharePoint). Google Workspace connectors work for everything except the Outlook-specific drafting steps.
- Optional: the Claude in Chrome extension, so `drop-draft` can stage replies straight into Outlook or Teams on the web.

## Why this exists
I'm not an engineer. I run operations, grants and reporting at a civic nonprofit, and I built this in Claude Code to handle the admin side of that job. It ships with a demo company so you can try it before pointing it at your own work. Take it, change it, make it yours.

Built by [Ali Lakhani](https://www.linkedin.com/in/alihayatlakhani/). More at [seconddeskhq.github.io](https://seconddeskhq.github.io).

## License
MIT. Free to use, change and share. See `LICENSE`.
