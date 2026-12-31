# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/anthropics/claude-plugins-official (commit c9308d8f85c0), plugin `math-proof`
- Author: Anthropic
- Source: https://github.com/anthropics/claude-plugins-official/tree/c9308d8f85c0dd11919e9c9620743e5246980241/plugins/math-proof/skills/siege
- Licence: Apache-2.0 (full text in LICENSE-UPSTREAM, copied from `plugins/math-proof/LICENSE`; the plugin has no NOTICE file)
- Date: 2026-12-31

## What changed

- `agents/`: the judge, worker and higher-effort worker instructions copied unchanged from the same plugin; the skill launches them but they were not in its folder.
- `SKILL.md`: when the three named sub-agents are not installed, it now launches general sub-agents that read the bundled instructions, instead of stopping.
- `SKILL.md`: the bookkeeping script is looked for only in this folder; the search in the plugin's folder and under `~/.claude`, the matching pre-approved commands, and the advice to reinstall the plugin were removed.
- `SKILL.md`: the command is written `/siege` instead of the plugin's own command name.
- `SKILL.md`: the AgentTask notice and a short "Before a run" note on usage, Python checks and reading the proof critically (from the plugin's README) added.

## What this copy can no longer do

- With general sub-agents, the original's tool limits are instructions only, and its effort levels and turn limits do not apply. From round 4 on, the workers are then more numerous but not set to a higher effort.
- To get those limits back in Claude Code, copy the files in `agents/` into your own agents folder; the skill then uses them by name.
- The plugin's lighter sister skill, `solo`, is not included.
