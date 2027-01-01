# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/anthropics/financial-services
- Source: https://github.com/anthropics/financial-services/tree/18162e3e891fc005e5e44523e392e73a1a202da8/plugins/vertical-plugins/investment-banking/skills/deal-tracker
- Licence: Apache-2.0 (full text in LICENSE-UPSTREAM, copied from `LICENSE`)
- Date: 2026-12-31

The author does not endorse AgentTask or this copy.

## What changed

Only `SKILL.md` was changed (AgentTask step, wave 2):

- A one-line notice that AgentTask modified the file was added below the front matter.
- One section, "AgentTask (optional)", was added after "Step 5: Output". With an AgentTask connector in the session, it offers to save the weekly deal review as a note and to create one linked task with one subtask for each of the open action items, after a search for existing ones and one question to the user. It tells the user that the results can hold personal, legal or financial details. Without a connector the section is skipped.

`LICENSE-UPSTREAM` and this file were added. Every other file is an unchanged copy.

## What was removed

Nothing was removed, and no sentence of the author was edited.

## Needs

Nothing beyond what the original skill needs. The added step needs an AgentTask connector; without one it is skipped.
