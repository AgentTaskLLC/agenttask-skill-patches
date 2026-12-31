# Scheduling CSV

This skill does not connect to a social scheduler. It writes a CSV the owner
imports into Buffer, Later, or the scheduler of their choice.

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
