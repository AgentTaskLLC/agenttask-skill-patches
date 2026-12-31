# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/seranking/seo-skills
- Source: https://github.com/seranking/seo-skills/tree/a681ed55113e92449fc9328337c8e1ce13509cfa/skills/seo-google
- Author: SE Ranking; scripts adapted from AgriciDaniel/claude-seo (MIT)
- Licence: MIT (see LICENSE-UPSTREAM)
- Date: 2026-12-31

## What changed

- Added `scripts/` with 12 Google scripts from the same repository. Why: every command needs them and they were outside the folder. Only a comment in `scripts/ga4_report.py` was edited (a vendor name).
- Added `install.sh` and `uninstall.sh` from the same repository. Why: setup needs them. Paths now point inside this folder, and `install.sh` asks before installing Python packages.
- Added `references/google-setup.md` (the upstream setup guide). Paths corrected and a table about other skills removed.
- `SKILL.md`: Added the notice; removed a dead example link; the user fills in credentials themselves; installing asks first; sending URLs to the Indexing API needs a clear yes; notes which commands have no script; softened "all APIs are free".
- `SKILL.md` and `references/cross-skill-integration.md`: Replaced the recipes for other skills with a short table of commands. Why: the patched versions of those skills take results as input and do not call Google.
- `references/supplementary-apis.md` and `references/keyword-planner-api.md`: Removed mentions of DataForSEO, a paid service.
- Added `LICENSE-UPSTREAM`, `LICENSE-AgriciDaniel.txt` and this file.

## What it can no longer do

Nothing the original folder could do alone. The `entity` and `safety` commands have no script upstream and are reference-only.
