# What AgentTask changed

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/seranking/seo-skills
- Source: https://github.com/seranking/seo-skills/tree/a681ed55113e92449fc9328337c8e1ce13509cfa/skills/ai-search-gaps-to-social-campaign
- Mirrored revision: a681ed55113e
- Licence: MIT (copied from `LICENSE` as LICENSE-UPSTREAM)
- Date of changes: 2026-12-31

## Changes

- `SKILL.md`: removed the prerequisites, the connection check and every SE Ranking and Planable tool call. The description no longer mentions them.
- `SKILL.md`: AI-visibility data now comes from the user's own export or from answers they copy from the AI engines. Shares are counted from that sample.
- `SKILL.md`: posts are delivered as drafts in a table or file.
- `SKILL.md`: automatic prompt tracking became a saved prompt list that is checked again by hand.
- Kept: the author's method, order of steps, content pointers and honesty rules.
- `SKILL.md`: added the one-line notice at the top.
- Added `LICENSE-UPSTREAM` and this file.

## What this copy can no longer do

- It cannot pull AI-visibility data, share of voice or prompt lists by itself.
- It cannot create or schedule posts in a tool, or track prompts automatically.

## AgentTask step (added 2026-12-31)

One section, "AgentTask (optional)", was added to `SKILL.md`, after "Output". With an AgentTask connector in the session, it offers to save the AI visibility campaign plan as a note and to create one linked task with one subtask for each of the post drafts, after a search for existing ones and one question to the user. Without a connector the section is skipped. Nothing else was changed or removed for this.
