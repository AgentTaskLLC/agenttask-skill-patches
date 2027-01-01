# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/rampstackco/claude-skills
- Source: https://github.com/rampstackco/claude-skills/tree/9d281db6e7a5c4a0084ba89c91633a07f5f7e42b/skills/seo-backlink-audit
- Licence: MIT (see LICENSE-UPSTREAM)
- Date: 2026-12-31

## Changes

- `SKILL.md`: description no longer names the Ahrefs MCP.
- `SKILL.md`: introduction says data comes from user exports, and what Search Console does not cover.
- `SKILL.md`: required input changed from an Ahrefs connection to exports.
- `SKILL.md`: three "Pull from Ahrefs" lists now read from the export.
- `SKILL.md`: workflow step 2 uses exports.
- `SKILL.md`: caution kept, Ahrefs name made general.
- `SKILL.md`: added the line that says AgentTask modified this copy.
- `references/toxic-link-criteria.md`: Ahrefs name made general.
- Added `LICENSE-UPSTREAM`: the upstream licence file, copied from the repository root.
- Added `AGENTTASK-CHANGES.md`: this file.

Why: the skill should be usable without an account at an outside SEO data service.

## What this copy can no longer do

It cannot look up backlinks, lost links or competitor links by itself. A free Search Console links export covers your own site only, so the competitor gap needs an export from another tool.

## AgentTask step (added 2026-12-31)

One section, "AgentTask (optional)", was added to `SKILL.md`, after "Output format". With an AgentTask connector in the session, it offers to save the backlink audit document as a note and to create one linked task with one subtask for each of the recommendations, after a search for existing ones and one question to the user. Without a connector the section is skipped. Nothing else was changed or removed for this.
