# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/seranking/seo-skills
- Source: https://github.com/seranking/seo-skills/tree/a681ed55113e92449fc9328337c8e1ce13509cfa/skills/seo-gaps-to-social-campaign
- Author: SE Ranking
- Licence: MIT (see LICENSE-UPSTREAM)
- Date: 2026-12-31

## What changed

- `SKILL.md`: Removed the SE Ranking and Planable connector checks, setup links and tool calls. Demand data comes from uploads and web search. Why: they need two vendor accounts.
- `SKILL.md`: Posts are written to a local file with proposed dates, not created in a scheduler. Why: the scheduler was a third-party service.
- `SKILL.md`: Added the one-line notice at the top.
- Added `LICENSE-UPSTREAM` and this file.

## What it can no longer do

It cannot look up search volume, difficulty, gaps or ranking losses by itself, or place drafts in a scheduler.

## AgentTask step (added 2026-12-31)

One section, "AgentTask (optional)", was added to `SKILL.md`, after "Output". With an AgentTask connector in the session, it offers to save the social campaign plan as a note and to create one linked task with one subtask for each of the post drafts, after a search for existing ones and one question to the user. Without a connector the section is skipped. Nothing else was changed or removed for this.
