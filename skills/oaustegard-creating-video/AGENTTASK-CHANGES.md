# What AgentTask changed

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/oaustegard/claude-skills
- Source: https://github.com/oaustegard/claude-skills/tree/b973e686133f250c715cb6bc4246dee57e8b5808/creating-video
- Mirrored revision: b973e686133f
- Licence: MIT (copied from `LICENSE` as LICENSE-UPSTREAM)
- Date of changes: 2026-12-31

## Changes

- `scripts/omni_generate.py` and `scripts/veo_generate.py`: deleted. Their only job was sending prompts and images to Google's video models through a Cloudflare gateway.
- `SKILL.md`: the generation stage and its keys, costs and retry notes were removed. The user now supplies the clips, and the assistant hands over the shot list and prompts.
- `SKILL.md`: advice that only applied to the removed models (reference tags, clip editing by id, model choice) was removed or reworded in general terms.
- `SKILL.md`: review now uses an ffmpeg contact sheet instead of the author's separate `parsing-video` skill. Links to that and other separate skills were removed.
- Kept unchanged: `scripts/assemble.py`, the continuity checklist and the prompt advice.
- `SKILL.md`: added the one-line notice at the top.
- Added `LICENSE-UPSTREAM` and this file.

## What this copy can no longer do

- It cannot generate video clips.
- It cannot edit a generated clip by its id.
