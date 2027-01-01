# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/zubair-trabzada/ai-trading-claude
- Source: https://github.com/zubair-trabzada/ai-trading-claude/tree/c6d7252211a72405cefaff3e62d27a032c58348c/trade
- Licence: MIT (the author's licence is in LICENSE-UPSTREAM)
- Date: 2026-12-31

## What was changed

- SKILL.md: added front matter (name and description); the original had none.
- SKILL.md: every command now points to its file in `shared/`, the five agent briefs to `agents/`, and the PDF step to `scripts/`; the original pointed to skills and agents that were not in the folder. If subagents are not available the five analyses are done one after another.
- shared/: added the author's 15 command files from `skills/trade-*/SKILL.md` at the same revision. All are unchanged except trade-report-pdf.md.
- shared/trade-report-pdf.md: rewrote step 4. The original called the script without a data file, which makes a demo report with sample numbers, and used a data layout the script does not read. It now passes one data file per ticker in the script's own layout, and says which findings the PDF cannot show.
- shared/trade-report-pdf.md: the step that installed reportlab by itself, with errors hidden, now asks the user first.
- agents/: added the author's five agent briefs, unchanged.
- scripts/generate_trade_pdf.py: added from the author's `scripts/`, with one check that stops and lists missing fields. The original filled gaps with sample prices and ratios.

## What this copy can no longer do

- One combined PDF for several tickers, or PDF pages for a portfolio, watchlist, screen or earnings calendar; the author's script never drew these.

## AgentTask step (added 2026-12-31)

One section, "AgentTask (optional)", was added to `SKILL.md`, after "File Output". With an AgentTask connector in the session, it offers to save the trade research report as a note, after a search for an existing note and one question to the user. It tells the user that the results can hold personal, legal or financial details. Without a connector the section is skipped. Nothing else was changed or removed for this.
