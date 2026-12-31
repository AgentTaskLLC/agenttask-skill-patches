# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/openaccountant/skills
- Source: https://github.com/openaccountant/skills/tree/f5abe381f24b5b7d59f1d0b4a825b14494ff2034/shared/depreciation-schedule
- Licence: MIT (full text in LICENSE-UPSTREAM)
- Date: 2026-12-31

## What changed

- `SKILL.md`: edited. The Wilson tools section became a list of what the user supplies; each workflow step that called a Wilson tool now uses the user's own export, with the assistant doing the searching, grouping and totalling; the "Without Wilson" section is kept as the by-hand spreadsheet method; the line at the top says the copy was modified.
- `LICENSE-UPSTREAM`: added. True copy of the author's licence file (`LICENSE` in the repository).
- `AGENTTASK-CHANGES.md`: added. This list.

## What this copy can no longer do

- It cannot read bank or bookkeeping data by itself; the user exports a file or types in the figures.
- It no longer tags transactions in a bookkeeping app; asset classes go in the new schedule only.

## Left as the author wrote it

- Tax figures, thresholds and dates are the author's, written around 2025. AgentTask did not check them against current rules.
