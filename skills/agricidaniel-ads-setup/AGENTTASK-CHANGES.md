# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/AgriciDaniel/claude-ads
- Source: https://github.com/AgriciDaniel/claude-ads/tree/660b53340df3a0fb58347d3b4ea5bd4feff3145b/plugins/paid-ads/skills/ads-setup
- Upstream revision copied: 660b53340df3
- Licence: MIT (see LICENSE-UPSTREAM)
- Date: 2026-12-31

## What changed

- shared/claude_ads_core/ and shared/control-plane/: copied unchanged from the author's repository, so the `claude-ads-core` commands work without the author's installer.
- SKILL.md, step 1: removed the pointer to the separate `ads-dna` skill.
- shared/references/: 1 of the author's checklist files copied; paths corrected.
- SKILL.md, last section: removed the author's `install.sh` step; the helper program is bundled and nothing is installed without asking.
- SKILL.md: added a 'Bundled files' section with the command to run, and changed reference paths to `shared/`.

The licence file, the upstream third-party notices and this file were also added.

## What the skill can no longer do

- Hand work over to the author's other `ads-*` skills, unless those are installed too.
- Use the author's managed installer, command menu or cockpit.
