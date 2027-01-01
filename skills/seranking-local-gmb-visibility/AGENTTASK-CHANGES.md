# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/seranking/seo-skills
- Source: https://github.com/seranking/seo-skills/tree/a681ed55113e92449fc9328337c8e1ce13509cfa/skills/local-gmb-visibility
- Author: SE Ranking
- Licence: MIT (see LICENSE-UPSTREAM)
- Date: 2026-12-31

## What changed

- `SKILL.md`: Removed the SE Ranking and Planable connector checks, setup links and tool calls. Why: they need two vendor accounts.
- `SKILL.md`: Rank tracking setup is now a dated city-by-city table the user fills from uploads or pasted results. Why: nothing here can track rankings by itself.
- `SKILL.md`: Posts are written to a local file for the user to publish, not created in a scheduler. Why: the scheduler was a third-party service.
- `SKILL.md`: Added the one-line notice at the top.
- Added `LICENSE-UPSTREAM` and this file.

## What it can no longer do

It can no longer track rankings automatically, read live city-level positions, or place drafts in a scheduler.

## AgentTask step (added 2026-12-31)

One section, "AgentTask (optional)", was added to `SKILL.md`, after "Output". With an AgentTask connector in the session, it offers to save the local visibility plan as a note and to create one linked task with one subtask for each of the post drafts, after a search for existing ones and one question to the user. Without a connector the section is skipped. Nothing else was changed or removed for this.
