# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/Aperivue/medsci-skills
- Source: https://github.com/Aperivue/medsci-skills/tree/fc74a452884872b0e5fb975b4a4b505304cb39b3/skills/contribute
- Upstream revision copied: fc74a4528848
- Licence: MIT (see LICENSE-UPSTREAM)
- Date: 2026-12-31

## What changed

- SKILL.md, Phase 0: when the author's installer record is missing, the user names the changed files and the assistant writes the list; no installer is run.
- SKILL.md, Phase 5: the backup promise now applies only to people who use the author's installer.
- scripts/submit_contribution.py: the text sent to the maintainer now says how the file list was made and that this copy was modified.
- tests/ and its line in skill.yml: removed, because the author's test needs the full repository layout.

The licence file, the upstream third-party notices and this file were also added.

## What the skill can no longer do

- Find changed files automatically, unless the author's MedSci installer was used.
