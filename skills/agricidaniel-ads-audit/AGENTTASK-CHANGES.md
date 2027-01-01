# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/AgriciDaniel/claude-ads
- Source: https://github.com/AgriciDaniel/claude-ads/tree/660b53340df3a0fb58347d3b4ea5bd4feff3145b/plugins/paid-ads/skills/ads-audit
- Upstream revision copied: 660b53340df3
- Licence: MIT (see LICENSE-UPSTREAM)
- Date: 2026-12-31

## What changed

- shared/claude_ads_core/ and shared/control-plane/: copied unchanged from the author's repository, so the `claude-ads-core` commands work without the author's installer.
- shared/scripts/: diagnose_portable.py copied unchanged from the author's repository.
- shared/references/: 25 of the author's checklist files copied; paths corrected, and one line about the author's main skill removed from worker-contract.md.
- SKILL.md: removed the text about the author's claude.ai ZIP and installer; kept the row limit for work without Python.
- SKILL.md, step 4: the two worker prompts are read from this folder, and run one after another when the assistant has no subagents.
- shared/agents/*.md: file paths now point inside this folder instead of the author's plugin folder.
- SKILL.md: added a 'Bundled files' section with the command to run, and changed reference paths to `shared/`.

The licence file, the upstream third-party notices and this file were also added.

## What the skill can no longer do

- Hand work over to the author's other `ads-*` skills, unless those are installed too.
- Use the author's managed installer, command menu or cockpit.

## AgentTask step (added 2026-12-31)

One section, "AgentTask (optional)", was added to `SKILL.md`, after "Procedure". With an AgentTask connector in the session, it offers to save the rendered audit report as a note and to create one linked task with one subtask for each of the prioritized actions, after a search for existing ones and one question to the user. Without a connector the section is skipped. Nothing else was changed or removed for this.
