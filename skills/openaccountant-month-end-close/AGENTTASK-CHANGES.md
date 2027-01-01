# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/openaccountant/skills
- Source: https://github.com/openaccountant/skills/tree/f5abe381f24b5b7d59f1d0b4a825b14494ff2034/business/month-end-close
- Licence: MIT (full text in LICENSE-UPSTREAM)
- Date: 2026-12-31

## What changed

- `SKILL.md`: edited. The Wilson tools section became a list of what the user supplies; each workflow step that called a Wilson tool now uses the user's own export, with the assistant doing the searching, grouping and totalling; the "Without Wilson" section is kept as the by-hand spreadsheet method; the line at the top says the copy was modified.
- `LICENSE-UPSTREAM`: added. True copy of the author's licence file (`LICENSE` in the repository).
- `AGENTTASK-CHANGES.md`: added. This list.

## What this copy can no longer do

- It cannot read bank or bookkeeping data by itself; the user exports a file or types in the figures.
- It no longer writes categories into a bookkeeping app; suggested categories go in a new column or file, and the user enters them in their own books.

## AgentTask step (added 2026-12-31)

One section, "AgentTask (optional)", was added to `SKILL.md`, after "Workflow". With an AgentTask connector in the session, it offers to save the month-end close summary as a note, after a search for an existing note and one question to the user. It tells the user that the results can hold personal, legal or financial details. Without a connector the section is skipped. Nothing else was changed or removed for this.
