# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/anthropics/financial-services
- Source: https://github.com/anthropics/financial-services/tree/18162e3e891fc005e5e44523e392e73a1a202da8/plugins/partner-built/spglobal/skills/tear-sheet
- Licence: Apache-2.0 (see LICENSE-UPSTREAM)
- Date: 2026-12-31

## What was changed

- `SKILL.md`, description, introduction and Step 3: the calls to the paid S&P Global / Kensho data tools were removed. The skill now uses uploaded files, then public filings, then asks once for what is missing.
- `SKILL.md`, footer text and `createFooter`: the fixed "S&P Capital IQ via Kensho" credit was replaced by the sources actually used, because the old line would be false here.
- `SKILL.md`, Data Integrity Rules 1, 5 and 10, private company handling and the intermediate file rule: reworded so they no longer name S&P tools. The rules themselves are kept.
- `SKILL.md`, Step 4: two paths that exist only in one hosted app were replaced, and the user is asked before a package is installed.
- `references/corp-dev.md`, `references/ib-ma.md`, `references/equity-research.md`, `references/sales-bd.md`: mentions of S&P tools and Capital IQ summaries were reworded. The query plans, sections, cut orders and formatting are unchanged.
- `LICENSE` (Copyright 2026-present Kensho Technologies, LLC) is kept as the author shipped it.
- `SKILL.md`: one line added at the top to say this copy is modified.
- `LICENSE-UPSTREAM` and `AGENTTASK-CHANGES.md`: added.

## What this copy can no longer do

- Pull S&P Capital IQ financials, consensus estimates, transcripts, deals or relationship data by itself.
- Fill consensus, forward multiples or private-company figures unless the user supplies them or they are public.

## AgentTask step (added 2026-12-31)

One section, "AgentTask (optional)", was added to `SKILL.md`, after "Step 4: Format as DOCX". With an AgentTask connector in the session, it offers to save the tear sheet as a note, after a search for an existing note and one question to the user. It tells the user that the results can hold personal, legal or financial details. Without a connector the section is skipped. Nothing else was changed or removed for this.
