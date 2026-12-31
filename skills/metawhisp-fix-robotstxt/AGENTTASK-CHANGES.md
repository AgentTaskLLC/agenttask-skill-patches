# AgentTask changes

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/metawhisp/best-aeo-skill
- Source: https://github.com/metawhisp/best-aeo-skill/tree/224600852709a546fdfc90f9005b67dd54988c39/skills/fix-robotstxt
- Commit: 224600852709
- Licence: MIT (see LICENSE-UPSTREAM)
- Date: 2026-12-31

## What was changed

- `SKILL.md`: the original calls `scripts/fix_robotstxt.py`, which does not exist in the repository. The assistant now edits the file itself: diff first, backup kept, existing blocks left alone.
- `SKILL.md`: added that training crawlers are the user's choice and that private paths must be repeated in each new block.

## What this copy can no longer do

- No command-line patcher.
