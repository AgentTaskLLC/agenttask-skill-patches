# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/rampstackco/claude-skills
- Source: https://github.com/rampstackco/claude-skills/tree/9d281db6e7a5c4a0084ba89c91633a07f5f7e42b/skills/seo-offpage
- Licence: MIT (see LICENSE-UPSTREAM)
- Date: 2026-12-31

## Changes

- `SKILL.md`: the required backlink tool became optional data the user supplies.
- `SKILL.md`: step 1 reads the data the user supplies.
- `SKILL.md`: added the line that says AgentTask modified this copy.
- Added `LICENSE-UPSTREAM`: the upstream licence file, copied from the repository root.
- Added `AGENTTASK-CHANGES.md`: this file.

Why: the skill should be usable without an account at an outside SEO data service.

## What this copy can no longer do

It cannot monitor backlinks or show a domain rating trend by itself. Those figures appear only if the user supplies an export.

## AgentTask step (added 2026-12-31)

One section, "AgentTask (optional)", was added to `SKILL.md`, after "Output format". With an AgentTask connector in the session, it offers to save the off-page strategy plan as a note and to create one linked task with one subtask for each of the tactics planned for the first quarter, after a search for existing ones and one question to the user. Without a connector the section is skipped. Nothing else was changed or removed for this.
