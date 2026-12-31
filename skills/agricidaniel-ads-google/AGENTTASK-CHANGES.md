# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/AgriciDaniel/claude-ads
- Source: https://github.com/AgriciDaniel/claude-ads/tree/c2b4bd3f2194a4d8de8b9f015d9806b0cb71f9e8/plugins/paid-ads/skills/ads-google
- Upstream revision copied: c2b4bd3f2194
- Licence: MIT (see LICENSE-UPSTREAM)
- Date: 2026-12-31

## What changed

- shared/claude_ads_core/ and shared/control-plane/: copied unchanged from the author's repository, so the `claude-ads-core` commands work without the author's installer.
- shared/scripts/: diagnose_portable.py copied unchanged from the author's repository.
- shared/references/: 7 of the author's checklist files copied; paths corrected, and one line about the author's main skill removed from worker-contract.md.
- SKILL.md, step 2: removed the text about the author's claude.ai ZIP and installer; kept the row limit for work without Python.
- SKILL.md: findings go to the user, because the author's 'conductor' skill is not part of this copy.
- SKILL.md: account changes stay written drafts for the user, instead of being passed to a separate skill.
- SKILL.md: added a 'Bundled files' section with the command to run, and changed reference paths to `shared/`.

The licence file, the upstream third-party notices and this file were also added.

## What the skill can no longer do

- Hand work over to the author's other `ads-*` skills, unless those are installed too.
- Use the author's managed installer, command menu or cockpit.
