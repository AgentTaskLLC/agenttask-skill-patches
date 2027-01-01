# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/rampstackco/claude-skills
- Source: https://github.com/rampstackco/claude-skills/tree/9d281db6e7a5c4a0084ba89c91633a07f5f7e42b/skills/seo-content-audit
- Licence: MIT (see LICENSE-UPSTREAM)
- Date: 2026-12-31

## Changes

- `SKILL.md`: step 5 plans the batches instead of carrying them out.
- `SKILL.md`: step 6 "Implement" now waits for the user to approve each batch and advises a backup.
- `SKILL.md`: backlink tool requirement now accepts an export or the Search Console links report.
- `SKILL.md`: added the line that says AgentTask modified this copy.
- `references/audit-template.md`: vendor examples replaced with an export or the Search Console links report.
- Added `LICENSE-UPSTREAM`: the upstream licence file, copied from the repository root.
- Added `AGENTTASK-CHANGES.md`: this file.

Why: redirects and deletions on a live site should happen only after the user agrees.

## What this copy can no longer do

It does not change the live website on its own. It still makes every keep, update, merge, redirect and delete recommendation.

## AgentTask step (added 2026-12-31)

One section, "AgentTask (optional)", was added to `SKILL.md`, after "Output format". With an AgentTask connector in the session, it offers to save the content audit summary report as a note and to create one linked task with one subtask for each of the implementation roadmap steps, after a search for existing ones and one question to the user. Without a connector the section is skipped. Nothing else was changed or removed for this.
