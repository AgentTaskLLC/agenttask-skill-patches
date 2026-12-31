# AgentTask changes

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/nitinjain999/platform-skills
- Source: https://github.com/nitinjain999/platform-skills/tree/3a8e52688150d4a6988345abe5491675b5f4f4b2/skills/backup-dr
- Commit: 3a8e52688150
- Licence: Apache-2.0 (see LICENSE-UPSTREAM)
- Date: 2026-12-31

## What was changed

- Added from the same repository revision: `references/backup-dr.md` and `examples/backup-dr/`. The author keeps these at the repository root, so the skill folder alone was incomplete.
- `SKILL.md` and `references/`: `/platform-skills:backup-dr` is now `/backup-dr`, because this copy is one skill and not the whole plugin. Editorial "full-plugin-only" markers removed.
- Where scripts come from: the steps that looked for the full plugin or asked for a clone of the repository now use the bundled `examples/` folder.
- `drill`: the one-command script is described as bundled instead of "in the full plugin". It is still run only after the user says yes.
- `SKILL.md`: added one line that the author's other skills are separate and optional.

## What this copy can no longer do

- It does not include the author's other `/platform-skills:` skills that it mentions as next steps.
