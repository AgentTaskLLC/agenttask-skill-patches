# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/rampstackco/claude-skills
- Source: https://github.com/rampstackco/claude-skills/tree/9d281db6e7a5c4a0084ba89c91633a07f5f7e42b/skills/seo-keyword-gap-audit
- Licence: MIT (see LICENSE-UPSTREAM)
- Date: 2026-12-31

## Changes

- `SKILL.md`: description no longer names the Ahrefs MCP.
- `SKILL.md`: introduction says data comes from user exports.
- `SKILL.md`: required input changed from an Ahrefs connection to exports.
- `SKILL.md`: difficulty score no longer tied to Ahrefs.
- `SKILL.md`: workflow step 2 uses exports.
- `SKILL.md`: caution kept, Ahrefs name dropped.
- `SKILL.md`: added the line that says AgentTask modified this copy.
- `references/opportunity-scoring-rubric.md`: volume comes from the export.
- `references/opportunity-scoring-rubric.md`: difficulty comes from the export.
- `references/opportunity-scoring-rubric.md`: caution kept, Ahrefs name made general.
- Added `LICENSE-UPSTREAM`: the upstream licence file, copied from the repository root.
- Added `AGENTTASK-CHANGES.md`: this file.

Why: the skill should be usable without an account at an outside SEO data service.

## What this copy can no longer do

It cannot pull keywords, volumes or difficulty scores by itself. The gap matrix needs a keyword export for each competitor from a tool the user already has.

## AgentTask step (added 2026-12-31)

One section, "AgentTask (optional)", was added to `SKILL.md`, after "Output format". With an AgentTask connector in the session, it offers to save the keyword gap audit document as a note and to create one linked task with one subtask for each of the quick wins, after a search for existing ones and one question to the user. Without a connector the section is skipped. Nothing else was changed or removed for this.
