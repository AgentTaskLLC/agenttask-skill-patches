# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/anthropics/financial-services
- Source: https://github.com/anthropics/financial-services/tree/18162e3e891fc005e5e44523e392e73a1a202da8/plugins/vertical-plugins/equity-research/skills/initiating-coverage
- Licence: Apache-2.0 (full text in LICENSE-UPSTREAM, copied from `LICENSE`)
- Date: 2026-12-31

The author does not endorse AgentTask or this copy.

## What changed

Only `SKILL.md` was changed (AgentTask step, wave 2):

- A one-line notice that AgentTask modified the file was added below the front matter.
- One section, "AgentTask (optional)", was added after "How to Use This Skill". With an AgentTask connector in the session, it offers to create one task for the initiation report workflow with one subtask for each of the five workflow tasks, and to mark them done as the work goes on, after a search for an existing task and one question to the user. Without a connector the section is skipped.

`LICENSE-UPSTREAM` and this file were added. Every other file is an unchanged copy.

## What was removed

Nothing was removed, and no sentence of the author was edited.

## Needs

Nothing beyond what the original skill needs. The added step needs an AgentTask connector; without one it is skipped.
