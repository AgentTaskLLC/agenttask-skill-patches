# Publishing and staging

One path: a scheduling CSV. The post is **never published** by this skill —
the owner imports the file and controls go-live.

---

## Before staging anything

1. **Every scheduled time must be in the future.** Calendars built weeks ago
   go stale quietly. Compare each time against now and surface any that have
   passed: "The Jul 8 post date has already passed. Skip it or move it?"
2. **Every asset URL must be a permanent export URL,** not an autofill
   response thumbnail. Those expire in minutes and attach as broken images.
3. **The caption must be the approved one,** not a later edit that skipped
   Checkpoint 3.

---

## Scheduling CSV

Write a CSV the owner can import into Buffer, Later, or their scheduler of
choice. If a file can't be written, show the rows in a code block instead.

Column headers:
```
Date,Time,Channel,Caption,ImageURL,Status
```

Example row:
```
2026-06-03,10:00 AM CDT,Instagram,"Summer Sale: 30% off candles ☀️ ...",https://canva.com/export/...,Ready
```

- One row per approved `Canva (social)` post. Email rows never go in the file.
- **Date and Time** must be in the future when the file is made. Use noon local time for the owner's timezone unless they say otherwise, and include the timezone.
- **Caption** is the approved text, in quotes, unchanged.
- **ImageURL** is the exported PNG link, not an autofill thumbnail. Ask the owner to save the images too, in case their scheduler cannot open a link.
- Schedulers name their columns differently. If an import fails, ask the owner for that tool's sample file and match its columns.

Tell the user: "I've prepared a scheduling CSV. Import it into the scheduler you use, for example Buffer or Later. Nothing goes out until you import it and schedule it there. [file path]"

---

## Email handoff

Email copy never goes in the CSV. Present the approved
subject, preheader, and body inline, grouped by send date, for the owner to
paste into whatever they send from:

```
Jul 11 — "Your service plan renews Aug 1"
Aug 5  — "Two tune-up slots left this month"
```

That is the whole handoff. Do not offer to send it, and do not build a Canva
design for it.
