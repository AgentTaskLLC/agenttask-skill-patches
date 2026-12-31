# What AgentTask changed

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/nowork-studio/toprank
- Source: https://github.com/nowork-studio/toprank/tree/7ab4b9fa8acd551f0ce326e1f21a62ee24fdeafd/skills/google-business-profile
- Mirrored revision: 7ab4b9fa8acd
- Licence: MIT (copied from `LICENSE` as LICENSE-UPSTREAM)
- Date of changes: 2026-12-31

## Changes

- `SKILL.md`: the original only pointed to `google-business-profile/WORKFLOW.md` outside the folder. That workflow text is now in `SKILL.md`, with the original front matter kept (mentions of NotFair in the description reworded).
- `SKILL.md` and copied files: removed the NotFair MCP connection, its setup steps, workspace and tool names. Account data now comes from a report the user exports, or from a connection to the platform the user already has.
- `shared/data-access.md`: new file written by AgentTask. It replaces `docs/mcp-connection.md`, which described the NotFair connection.
- Copied in from the same repository and revision, because the workflow reads them: `shared/safety.md`.
- Paths between files rewritten to match this folder. `/notfair:` prefixes on related skill names removed.
- `SKILL.md`: removed the tables of NotFair tool names. What each tool read or changed is kept as a list of what to ask for and what can be prepared.
- `SKILL.md`: added the one-line notice at the top.
- Added `LICENSE-UPSTREAM` and this file.

## What this copy can no longer do

- It cannot read or change a listing by itself. It works from what the user supplies, and gives text and settings for the user to enter.
- It no longer lists tool names, preview tokens or batch updates, which belonged to the NotFair service.
