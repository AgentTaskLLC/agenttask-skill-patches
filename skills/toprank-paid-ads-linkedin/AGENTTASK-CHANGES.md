# What AgentTask changed

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/nowork-studio/toprank
- Source: https://github.com/nowork-studio/toprank/tree/7ab4b9fa8acd551f0ce326e1f21a62ee24fdeafd/skills/paid-ads-linkedin
- Mirrored revision: 7ab4b9fa8acd
- Licence: MIT (copied from `LICENSE` as LICENSE-UPSTREAM)
- Date of changes: 2026-12-31

## Changes

- `SKILL.md`: the original only pointed to `paid-ads/paid-ads-linkedin/WORKFLOW.md` outside the folder. That workflow text is now in `SKILL.md`, with the original front matter kept (mentions of NotFair in the description reworded).
- `SKILL.md` and copied files: removed the NotFair MCP connection, its setup steps, workspace and tool names. Account data now comes from a report the user exports, or from a connection to the platform the user already has.
- `shared/data-access.md`: new file written by AgentTask. It replaces `docs/mcp-connection.md`, which described the NotFair connection.
- Copied in from the same repository and revision, because the workflow reads them: `shared/measurement-framework.md`, `shared/operating-contract.md`, `shared/safety.md`.
- Paths between files rewritten to match this folder. `/notfair:` prefixes on related skill names removed.
- `SKILL.md`: added the one-line notice at the top.
- Added `LICENSE-UPSTREAM` and this file.

## What this copy can no longer do

- It cannot read or change a LinkedIn Ads account by itself. Without the user's own connection it works from exported reports and gives a change list for the user to apply.
- Hand-offs to related skills (for example an audit or copy skill) only work if those are installed.

## AgentTask step (added 2026-12-31)

One section, "AgentTask (optional)", was added to `SKILL.md`, after "Execute approved changes safely". With an AgentTask connector in the session, it offers to save the account review as a note and to create one linked task with one subtask for each of the proposed changes, after a search for existing ones and one question to the user. It tells the user that the results can hold personal, legal or financial details. Without a connector the section is skipped. Nothing else was changed or removed for this.
