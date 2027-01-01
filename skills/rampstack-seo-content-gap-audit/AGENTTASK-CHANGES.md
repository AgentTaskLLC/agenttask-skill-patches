# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/rampstackco/claude-skills
- Source: https://github.com/rampstackco/claude-skills/tree/9d281db6e7a5c4a0084ba89c91633a07f5f7e42b/skills/seo-content-gap-audit
- Licence: MIT (see LICENSE-UPSTREAM)
- Date: 2026-12-31

## Changes

- `SKILL.md`: description no longer names the Ahrefs MCP.
- `SKILL.md`: introduction says data comes from user exports or from reading public pages.
- `SKILL.md`: required input changed from an Ahrefs connection to an optional export.
- `SKILL.md`: the paragraph on Ahrefs, Similarweb and Semrush now describes the kinds of export, not the vendors.
- `SKILL.md`: sources for missing topics no longer need Ahrefs.
- `SKILL.md`: step 2 wording: collected, not pulled from a service.
- `SKILL.md`: step 3 wording: collected, not pulled from a service.
- `SKILL.md`: added the line that says AgentTask modified this copy.
- `references/content-decision-matrix.md`: Ahrefs name replaced.
- Added `LICENSE-UPSTREAM`: the upstream licence file, copied from the repository root.
- Added `AGENTTASK-CHANGES.md`: this file.

Why: the skill should be usable without an account at an outside SEO data service.

## What this copy can no longer do

It cannot pull competitor pages, rankings or traffic figures by itself. Without a competitor export, missing topics come only from reading public pages, with no traffic numbers.

## AgentTask step (added 2026-12-31)

One section, "AgentTask (optional)", was added to `SKILL.md`, after "Output format". With an AgentTask connector in the session, it offers to save the content gap audit document as a note and to create one linked task with one subtask for each of the roadmap actions for the first quarter, after a search for existing ones and one question to the user. Without a connector the section is skipped. Nothing else was changed or removed for this.
