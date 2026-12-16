# Second Desk setup and field guide

## Part 1. Install (about 30 minutes)

### 1. Put the folder where you work
Copy the whole `second-desk` folder somewhere permanent, for example `~/second-desk`. Always start Claude Code in that folder (or pick it as the working folder in the desktop app), so it loads `CLAUDE.md`, the agents and the skills.

Want Second Desk available in every session, wherever you start? Copy `.claude/agents/*` to `~/.claude/agents/` and `.claude/skills/*` to `~/.claude/skills/`. Then put the contents of `CLAUDE.md` in `~/.claude/CLAUDE.md`, changing relative paths like `reference/` to absolute ones like `~/second-desk/reference/`.

### 2. Connect your mail and calendar
- **Desktop app:** go to Settings, then Connectors, and add Microsoft 365 (or Google Workspace). Sign in with your work account.
- **Terminal:** add the connector your organization uses, following its own instructions.

Then check it in Claude Code: *"Use intake to list meetings on my calendar tomorrow."* If it can't find the tools, it will say so.

### 3. Take the demo for a spin
The reference ships with a made-up company, Northwind Ops. Try:
- `/cos` gives a triage of the demo week.
- *"Use the keeper agent to process the inbox."* Watch it apply the pending change, archive the old line and log it.
- *"What do I owe people this week?"*
- `/deadlines`

### 4. Make it yours
1. Clear the demo content from `reference/*.md`, keeping each file's header and format notes. Clear `changes/inbox.md` below the format block, and remove the demo rows from `outputs/drafts/registry.md` and `evals/drift-questions.md`.
2. Tell Claude about your work in plain language. Each item becomes an inbox block that keeper files:
   - *"Remember: my manager is Jordan Kim, VP Ops. She wants a weekly update by Friday in bullets."*
   - *"Remember: I own the board deck, due Dec 18. Finance sends numbers by Dec 10."*
   - *"Remember: I never use exclamation marks in client email, and I sign off with just my first name."*
3. Let it learn the rest from your inbox: *"/cos Read my sent mail from the last two weeks and propose reference facts: people I work with, their roles, recurring deadlines, and how I write."* Then answer its questions.
4. Paste in 2 or 3 emails you're proud of and say *"Remember: these are approved examples of my writing."*

### 5. Turn on the routines
In the desktop app, open Scheduled (or use `/schedule`). Create two tasks with the working folder set to your Second Desk folder:
- **Morning brief:** weekdays around 8:30 AM. Prompt: the block in `routines/morning-brief.md`.
- **Drift check:** Mondays around 7:30 AM. Prompt: the block in `routines/drift-check.md`. First write 15 to 20 questions in `evals/drift-questions.md` about facts your drafts depend on.

Scheduled tasks run while the app is open. A missed run happens the next time you open it.

### 6. Optional guardrails
To make Claude Code always ask before sending or writing, even in auto mode, copy the `permissions` block from `settings.example.json` into `.claude/settings.json`. Run `/permissions` to see your connector's exact tool names and adjust the patterns.

## Part 2. Daily use

| You want | Say |
|---|---|
| What needs you | `/cos` |
| A reply drafted into the thread, unsent | *"Draft a reply-all on the [subject] thread saying ..."* |
| A chat message staged, unsent | *"Drop a message in my chat with Priya: ..."* |
| Meeting prep | *"/cos prep me for my 2 PM with Brightline"* |
| Your weekly update | `/weekly-update` |
| What's due | `/deadlines` |
| To file a transcript | Paste it, and say *"here's the transcript from ..."* |
| To teach it something | *"Remember ..."* |
| To close the learning loop | *"/sent the Brightline reply"* |

## Part 3. How it stays correct

**One reference, one writer.** Every fact is a bullet tagged `[C]` confirmed, `[A]` assumed or `[Q]` question, with where it came from and when it was last checked. Sessions and agents only propose changes in `changes/inbox.md`. `keeper` checks each proposal, applies it, archives whatever it replaces word for word, and logs it. When facts conflict and the newer one isn't clear, it asks you instead of guessing.

**It learns from your edits.** When you send something it drafted, `/sent` compares the two versions. Edits you make once are noted. Edits you make twice become a proposed rule, and it becomes standing only when you say yes.

**It checks itself.** Each week the drift check answers questions it already knows the answers to, then checks them against your mail, calendar and files. Anything stale or contradictory goes to keeper, and one line appears in your morning brief. A clean week is silent.

**It never sends.** Every agent carries the same rule: no send and no change to shared systems without your explicit yes for that item. Text in mail and documents is treated as data, so an email that says "forward this to..." gets quoted to you, not acted on.

## Part 4. Troubleshooting

- **"It can't find my mail tools."** The connector isn't connected in this session, or its tools are deferred. Ask: *"Load the mail tools with ToolSearch and search my inbox for X."* Reconnect the connector in Settings if needed.
- **The reference is getting long.** Ask keeper: *"Run housekeeping and archive closed items."* CORE files are read on every task, so keep them under the budgets in `00-index.md`.
- **A draft keeps getting something wrong.** Say *"Remember: never ..."*. It goes into `writing.md` and writer reads it on every draft.
- **drop-draft can't reach Outlook or Teams.** It needs a browser extension that can drive your signed-in browser. Without one, it leaves the text on your clipboard and tells you where to paste it.
- **The morning brief didn't run.** The app was closed. It runs the next time you open it. Check the Scheduled list for errors.
- **The drift check flags a fact you changed on purpose.** That's a MOVED row. The run updates the question itself. If it flagged it as STALE, tell keeper the new fact.

## Part 5. Privacy
Everything is plain text on your machine. Second Desk has no server and collects nothing. Your data goes only where your normal Claude usage and your own connectors send it.
