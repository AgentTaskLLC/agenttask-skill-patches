# AgentTask changes

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/metawhisp/best-aeo-skill
- Source: https://github.com/metawhisp/best-aeo-skill/tree/224600852709a546fdfc90f9005b67dd54988c39/skills/compare
- Commit: 224600852709
- Licence: MIT (see LICENSE-UPSTREAM)
- Date: 2026-12-31

## What was changed

- `scripts/` added from the repository root (12 files, Python standard library only). They fetch only the site being checked.
- `scripts/audit.py`: fix hints pointed to a `bestaeo` command that is not part of this skill; they are now plain descriptions, and the "apply all in one command" line is gone.
- `SKILL.md`: the original calls `scripts/compare.py`, which does not exist in the repository. The assistant now runs the audit per site and builds the comparison itself.

## What this copy can no longer do

- No single comparison command and no HTML output.
