# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/Sushegaad/Claude-Skills-Governance-Risk-and-Compliance
- Source: https://github.com/Sushegaad/Claude-Skills-Governance-Risk-and-Compliance/tree/ff60e51ce980e93bd113516e9cde4e926e57f108/plugins/saudi-arabia-grc/skills/saudi-arabia-grc
- Licence: MIT (full text in LICENSE-UPSTREAM, copied from `LICENSE`)
- Date: 2026-12-31

The author does not endorse AgentTask or this copy.

## What changed

Only `SKILL.md` was changed (AgentTask step, wave 2):

- A one-line notice that AgentTask modified the file was added below the front matter.
- One section, "AgentTask (optional)", was added after "Answer-completeness rules (graded details - include even when not asked)". With an AgentTask connector in the session, it offers to save the Saudi compliance assessment as a note and to create one linked task with one subtask for each of the gaps and roadmap steps, after a search for existing ones and one question to the user. It tells the user that the results can hold personal, legal or financial details. Without a connector the section is skipped.

`LICENSE-UPSTREAM` and this file were added. Every other file is an unchanged copy.

## What was removed

Nothing was removed, and no sentence of the author was edited.

## Needs

Nothing beyond what the original skill needs. The added step needs an AgentTask connector; without one it is skipped.
