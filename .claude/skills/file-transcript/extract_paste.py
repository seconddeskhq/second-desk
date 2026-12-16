#!/usr/bin/env python3
"""Save a transcript the user pasted into a Claude Code chat, word for word, from the session log.

Usage:
  python3 -I extract_paste.py --contains "first few words" --out PATH [--title "..."] [--note "..."] [--session FILE.jsonl] [--dry-run]

Finds the LATEST user message in the session log whose text contains --contains, takes the
<pasted_content> block if there is one (else the whole message), and writes it to --out with an
optional header. Never overwrites an existing file.
Default session log: the most recently modified .jsonl under ~/.claude/projects/.
"""
import argparse, glob, json, os, re, sys

ap = argparse.ArgumentParser()
ap.add_argument("--contains", required=True)
ap.add_argument("--out", required=True)
ap.add_argument("--title", default="")
ap.add_argument("--note", default="")
ap.add_argument("--session", default="")
ap.add_argument("--dry-run", action="store_true")
a = ap.parse_args()

session = a.session
if not session:
    files = glob.glob(os.path.expanduser("~/.claude/projects/*/*.jsonl"))
    if not files:
        sys.exit("no session logs found under ~/.claude/projects/; pass --session")
    session = max(files, key=os.path.getmtime)

hit = None
with open(session, encoding="utf-8") as f:
    for line in f:
        try:
            d = json.loads(line)
        except ValueError:
            continue
        if d.get("type") != "user":
            continue
        c = d.get("message", {}).get("content")
        texts = [c] if isinstance(c, str) else [x.get("text", "") for x in (c or []) if isinstance(x, dict)]
        for t in texts:
            if t and a.contains in t:
                hit = t
if hit is None:
    sys.exit(f"no user message containing {a.contains!r} in {session}")

blocks = re.findall(r"<pasted_content[^>]*>\s*(.*?)\s*</pasted_content", hit, re.S)
if blocks:
    match = [b for b in blocks if a.contains in b]
    body = max(match or blocks, key=len)
else:
    body = hit.strip()

out = os.path.expanduser(a.out)
print(f"session: {session}\nchars: {len(body)}\nstart: {body[:80]!r}\nend:   {body[-60:]!r}")
if a.dry_run:
    sys.exit(0)
if os.path.exists(out):
    sys.exit(f"refusing to overwrite {out}")
os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
hdr = (f"# {a.title}\n" if a.title else "") + (f"{a.note}\n" if a.note else "")
if hdr:
    hdr += "\n---\n\n"
with open(out, "w", encoding="utf-8") as f:
    f.write(hdr + body + "\n")
print(f"saved: {out}")
