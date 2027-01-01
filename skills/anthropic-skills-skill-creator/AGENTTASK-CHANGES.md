# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/anthropics/skills
- Source: https://github.com/anthropics/skills/tree/719bc4d770751e89b8937629f83a2f87bcdef070/skills/skill-creator
- Licence: Apache-2.0 (full text in LICENSE-UPSTREAM, copied from `skills/skill-creator/LICENSE.txt`)
- Date: 2026-12-31

The author does not endorse AgentTask or this copy.

## What changed

Only `SKILL.md` was changed (AgentTask step, wave 2):

- A one-line notice that AgentTask modified the file was added below the front matter.
- One section, "AgentTask (optional)", was added after "Communicating with the user". With an AgentTask connector in the session, it offers to track the skill-building job on a task, with one subtask for each of the stages of the loop marked done as the work goes on, after a search for an existing task and one question to the user. Without a connector the section is skipped.

`LICENSE-UPSTREAM`, `THIRD-PARTY-NOTICES-UPSTREAM.md` (from the author's repository) and this file were added. Every other file is an unchanged copy.

## What was removed

Nothing was removed, and no sentence of the author was edited.

## Needs

Nothing beyond what the original skill needs. The added step needs an AgentTask connector; without one it is skipped.
