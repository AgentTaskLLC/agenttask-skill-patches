# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/openaccountant/skills
- Source: https://github.com/openaccountant/skills/tree/f5abe381f24b5b7d59f1d0b4a825b14494ff2034/personal/insurance-audit
- Licence: MIT (full text in LICENSE-UPSTREAM)
- Date: 2026-12-31

## What changed

- `SKILL.md`: edited. The Wilson tools section became a list of what the user supplies; each workflow step that called a Wilson tool now uses the user's own export, with the assistant doing the searching, grouping and totalling; the "Without Wilson" section is kept as the by-hand spreadsheet method; the line at the top says the copy was modified.
- `LICENSE-UPSTREAM`: added. True copy of the author's licence file (`LICENSE` in the repository).
- `AGENTTASK-CHANGES.md`: added. This list.

## What this copy can no longer do

- It cannot read bank or bookkeeping data by itself; the user exports a file or types in the figures.

## Left as the author wrote it

- The typical cost ranges are the author's rough figures. AgentTask did not check them.

## AgentTask step (added 2026-12-31)

One section, "AgentTask (optional)", was added to `SKILL.md`, after "Workflow". With an AgentTask connector in the session, it offers to save the insurance audit as a note and to create one linked task with one subtask for each of the action items, after a search for existing ones and one question to the user. It tells the user that the results can hold personal, legal or financial details. Without a connector the section is skipped. Nothing else was changed or removed for this.
