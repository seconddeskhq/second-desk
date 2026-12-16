---
name: drop-draft
description: Stage a drafted reply in the user's mail (reply or reply-all in an existing thread, or a new message) or in a chat box, WITHOUT sending, then save the as-drafted copy and log it. Use when the user says "draft a reply on the thread", "put it in my drafts", "drop it in my chat to X, don't send", "reply on that email".
---

# drop-draft: stage it, never send it

Input: $ARGUMENTS (who, which thread or chat, what to say). The user sends. You never click Send, and you never press Enter in a chat box.

## 1. Write and save the text
- Use the `writer` rules and `reference/writing.md`. A chat message reads like the user typed it: short, casual, no headings.
- Save the exact text to `outputs/drafts/<topic>/<YYYY-MM-DD>-<name>-AS-DRAFTED.md`, with header lines for channel and recipients.
- Copy the body only to the clipboard (write the body without the header to a temp file first): macOS `pbcopy < body.txt`, Windows `clip < body.txt`, Linux `xclip -selection clipboard < body.txt`. If none works, show the text for the user to copy.

## 2a. Mail: reply in a thread
1. Find the thread with the mail connector's search. Take the latest message, and read it to get To and CC. **Never address a mailing list that goes outside the organization.** Strip it and ask the user.
2. If a browser tool is available (for example Claude in Chrome, signed in to Outlook or Gmail on the web): open the message's web link, click Reply all (or Reply), and confirm the body has focus. In the page, `document.activeElement.isContentEditable` should be true. Then paste.
3. Check the draft: the text is in place, the recipients are right, and the signature sits below. Mail autosaves; cmd+s forces a save.
4. Verify that it appears in the Drafts folder through mail search.
- No browser tool? Give the user the text and the recipients, and tell them it's on their clipboard.

## 2b. Chat (Teams, Slack)
1. In the browser, open the chat with the person. Click the message box and confirm it has focus (`isContentEditable` is true).
2. **Paste only, with cmd+v.** Never type multi-line text, because Enter sends. Never press Enter or Return.
3. Take a screenshot showing the text unsent in the box.

## 3. Log it
- Add a row to `outputs/drafts/registry.md`: ID, date, type, recipient, AS-DRAFTED path, where it is ("unsent, user sends"), due, status `drafted`.
- New facts in the message (a date, a status)? Add an inbox block.
- Tell the user where it is, and quote the exact text.

## Gotchas
- Outlook's "not responding to the latest message" banner usually means the new draft itself. Check the thread for a newer message from a real person before worrying.
- Out-of-office notices show up in the compose banner. Pass them on to the user.
- Focus can sit on an iframe instead of the body. Never select all or delete unless the active element is the box you expect.
- If the browser extension disconnects, retry once. Then leave the text on the clipboard and tell the user.
- When the user says they sent it, run `/sent`.
