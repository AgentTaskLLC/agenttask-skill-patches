# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/rampstackco/claude-skills
- Source: https://github.com/rampstackco/claude-skills/tree/9d281db6e7a5c4a0084ba89c91633a07f5f7e42b/skills/seo-traffic-diagnosis
- Licence: MIT (see LICENSE-UPSTREAM)
- Date: 2026-12-31

## Changes

- `SKILL.md`: description no longer names the Ahrefs MCP.
- `SKILL.md`: introduction says data comes from user exports.
- `SKILL.md`: required input changed from an Ahrefs connection to exports.
- `SKILL.md`: rank history comes from an export.
- `SKILL.md`: Similarweb and Ahrefs replaced by optional competitor exports.
- `SKILL.md`: caution kept, Ahrefs name made general.
- `SKILL.md`: added the line that says AgentTask modified this copy.
- `references/diagnosis-checklist.md`: source is an export.
- `references/diagnosis-checklist.md`: search result check done by web search, past results only from an export.
- `references/diagnosis-checklist.md`: source replaced.
- `references/diagnosis-checklist.md`: done by web search.
- `references/diagnosis-checklist.md`: source is an optional export.
- Added `LICENSE-UPSTREAM`: the upstream licence file, copied from the repository root.
- Added `AGENTTASK-CHANGES.md`: this file.

Why: the skill should be usable without an account at an outside SEO data service.

## What this copy can no longer do

It cannot pull rank history, past search result pages or competitor traffic by itself. Those checks are reported as gaps unless the user supplies an export.

## AgentTask step (added 2026-12-31)

One section, "AgentTask (optional)", was added to `SKILL.md`, after "Output format". With an AgentTask connector in the session, it offers to save the traffic diagnosis document as a note and to create one linked task with one subtask for each of the fixes in the action plan, after a search for existing ones and one question to the user. Without a connector the section is skipped. Nothing else was changed or removed for this.
