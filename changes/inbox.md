# Change inbox (append-only)

Any session or agent may append. Only `keeper` processes. Never edit or delete a block; keeper marks each one PROCESSED with the date and the outcome.

Block format:

```
### <YYYY-MM-DD HH:MM> | <who proposed it> | <target file>
Change: add | update | supersede | question
Fact: <the fact, written in reference format, with its tag>
Source: <where it came from>
Status: <PENDING when you add it>
```

---

### 2026-11-13 09:30 | demo | priorities.md
Change: update
Fact: The Brightline renewal call is confirmed for Fri Nov 20, 2:00 PM; the commitment to confirm a time with Marcus is done [C]
Source: email "Re: Renewal timeline" from Marcus Lee, 2026-11-13
Status: PENDING
