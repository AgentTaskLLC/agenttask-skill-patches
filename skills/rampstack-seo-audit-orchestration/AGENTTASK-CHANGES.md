# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/rampstackco/claude-skills
- Source: https://github.com/rampstackco/claude-skills/tree/9d281db6e7a5c4a0084ba89c91633a07f5f7e42b/skills/seo-audit-orchestration
- Licence: MIT (see LICENSE-UPSTREAM)
- Date: 2026-12-31

## Changes

- `SKILL.md`: description no longer says the Ahrefs MCP powers it.
- `SKILL.md`: the assumption that the Ahrefs MCP is connected became a note that data comes from user exports.
- `SKILL.md`: required input changed from an Ahrefs connection to exports.
- `SKILL.md`: data pulls became a request for exports.
- `SKILL.md`: Ahrefs product name replaced with a general one.
- `SKILL.md`: heading no longer refers to Ahrefs.
- `SKILL.md`: says what to do when a sibling skill is not installed, because they are separate skills.
- `SKILL.md`: workflow steps 2 and 3 use exports instead of Ahrefs access.
- `SKILL.md`: caution kept, Ahrefs name made general.
- `SKILL.md`: added the line that says AgentTask modified this copy.
- `references/audit-rollup-template.md`: data source name made general.
- `references/audit-rollup-template.md`: caution kept, Ahrefs name made general.
- `references/audit-rollup-template.md`: Ahrefs name made general.
- Added `LICENSE-UPSTREAM`: the upstream licence file, copied from the repository root.
- Added `AGENTTASK-CHANGES.md`: this file.

Why: the skill should be usable without an account at an outside SEO data service.

## What this copy can no longer do

It cannot pull keyword, backlink, crawl or ranking data by itself; the user supplies exports. Themes that need missing data are reported as gaps.

## AgentTask step (added 2026-12-31)

One section, "AgentTask (optional)", was added to `SKILL.md`, after "Output format". With an AgentTask connector in the session, it offers to save the rollup audit report as a note and to create one linked task with one subtask for each of the 90-day roadmap items, after a search for existing ones and one question to the user. Without a connector the section is skipped. Nothing else was changed or removed for this.
