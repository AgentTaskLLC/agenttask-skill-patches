# AgentTask changes

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/metawhisp/best-aeo-skill
- Source: https://github.com/metawhisp/best-aeo-skill/tree/224600852709a546fdfc90f9005b67dd54988c39/skills/fix-content
- Commit: 224600852709
- Licence: MIT (see LICENSE-UPSTREAM)
- Date: 2026-12-31

## What was changed

- `SKILL.md`: the original calls `scripts/fix_content.py`, which does not exist in the repository. The assistant now does the rewrite itself, shows it first and writes only after a yes.
- `SKILL.md`: added that quotes and statistics must come from the user or an opened source, and that the percentages are the author's claims.

## What this copy can no longer do

- No command-line rewrite with `--apply`.
