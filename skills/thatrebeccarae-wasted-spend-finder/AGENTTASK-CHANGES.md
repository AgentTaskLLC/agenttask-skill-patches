# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/thatrebeccarae/claude-marketing
- Source: https://github.com/thatrebeccarae/claude-marketing/tree/3de384f0e2311bb2710a7fe0d8051f0507ab5fd2/skills/wasted-spend-finder
- Licence: MIT (full text in LICENSE-UPSTREAM, copied from `skills/wasted-spend-finder/LICENSE`)
- Date: 2026-12-31

The author does not endorse AgentTask or this copy.

## What changed

Only `SKILL.md` was changed (AgentTask step, wave 2):

- A one-line notice that AgentTask modified the file was added below the front matter.
- One section, "AgentTask (optional)", was added after "5. Validate". With an AgentTask connector in the session, it offers to create one task for the wasted spend analysis with one subtask for each of the exclusion lists to review, after a search for an existing task and one question to the user. It tells the user that the results can hold personal, legal or financial details. Without a connector the section is skipped.

`LICENSE-UPSTREAM` and this file were added. Every other file is an unchanged copy.

## What was removed

Nothing was removed, and no sentence of the author was edited.

## Needs

Nothing beyond what the original skill needs. The added step needs an AgentTask connector; without one it is skipped.
