# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/anthropics/claude-plugins-official
- Source: https://github.com/anthropics/claude-plugins-official/tree/c9308d8f85c0dd11919e9c9620743e5246980241/plugins/receipts/skills/receipts
- Licence: Apache-2.0 (full text in LICENSE-UPSTREAM, copied from `plugins/receipts/LICENSE`)
- Date: 2026-12-31

The author does not endorse AgentTask or this copy.

## What changed

Only `SKILL.md` was changed (AgentTask step, wave 2):

- A one-line notice that AgentTask modified the file was added below the front matter.
- One section, "AgentTask (optional)", was added after "Step 6 — wrap up". With an AgentTask connector in the session, it offers to save the usage report as a note, after a search for an existing note and one question to the user. It tells the user that the results can hold personal, legal or financial details. Without a connector the section is skipped.

`LICENSE-UPSTREAM` and this file were added. Every other file is an unchanged copy.

## What was removed

Nothing was removed, and no sentence of the author was edited.

## Needs

Nothing beyond what the original skill needs. The added step needs an AgentTask connector; without one it is skipped.
