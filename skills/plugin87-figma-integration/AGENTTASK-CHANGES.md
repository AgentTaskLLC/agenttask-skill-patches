# What AgentTask changed

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/plugin87/ux-ui-agent-skills
- Source: https://github.com/plugin87/ux-ui-agent-skills/tree/d0ee2fa38edea5eba0b3d3a4a43f6b7e9ab923a6/.claude/skills/figma-integration
- Mirrored revision: d0ee2fa38ede
- Licence: MIT (copied from `LICENSE` as LICENSE-UPSTREAM)
- Date of changes: 2026-12-31

## Changes

- `workflows/figma-integration.md`, `tokens/`, `components/`, `scripts/validate_tokens.py`: copied in from the same repository and revision, because the skill reads or runs them.
- `SKILL.md`: the Requirements section told the user to install the full kit from npm, and to fall back to a guidance-only mode. It now says which files are included.
- `SKILL.md`: paths rewritten to this folder. The token check now takes the path to the project's own tokens.
- `workflows/figma-integration.md`: the pointer to the kit's `CLAUDE.md` for the 8 states now points to `tokens/states.json`.
- Links in the copied files to kit files that are not included were turned into plain text (6).
- `SKILL.md`: added the one-line notice at the top.
- Added `LICENSE-UPSTREAM` and this file.

## What this copy can no longer do

- The kit's other checking scripts, references and design-system library are not included.
- Reading or writing a Figma file still needs the user's own Figma account and connection.
