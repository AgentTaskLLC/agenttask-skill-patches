# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/rampstackco/claude-skills
- Source: https://github.com/rampstackco/claude-skills/tree/9d281db6e7a5c4a0084ba89c91633a07f5f7e42b/skills/seo-rank-tracking
- Licence: MIT (see LICENSE-UPSTREAM)
- Date: 2026-12-31

## Changes

- `SKILL.md`: description no longer names the Ahrefs MCP.
- `SKILL.md`: introduction says data comes from user exports.
- `SKILL.md`: source of ranked keywords is an export.
- `SKILL.md`: required Ahrefs write access removed.
- `SKILL.md`: source of money keywords is an export.
- `SKILL.md`: step 5 no longer creates Ahrefs projects; it writes a list the user loads.
- `SKILL.md`: step 7 no longer connects a notification system.
- `SKILL.md`: added the line that says AgentTask modified this copy.
- Added `LICENSE-UPSTREAM`: the upstream licence file, copied from the repository root.
- Added `AGENTTASK-CHANGES.md`: this file.

Why: the skill should be usable without an account at an outside SEO data service.

## What this copy can no longer do

It does not check rankings, create tracker projects or send alerts by itself. It designs the keyword set, baseline, thresholds and dashboard, and applies them to each export the user brings.

## AgentTask step (added 2026-12-31)

One section, "AgentTask (optional)", was added to `SKILL.md`, after "Output format". With an AgentTask connector in the session, it offers to save the rank tracking setup or rank report as a note, after a search for an existing note and one question to the user. Without a connector the section is skipped. Nothing else was changed or removed for this.
