# What AgentTask changed

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/oaustegard/claude-skills
- Source: https://github.com/oaustegard/claude-skills/tree/b973e686133f250c715cb6bc4246dee57e8b5808/drawing-video
- Mirrored revision: b973e686133f
- Licence: MIT (copied from `LICENSE` as LICENSE-UPSTREAM)
- Date of changes: 2026-12-31

## Changes

- `SKILL.md`: removed the step that sent the video to Gemini to describe it. The assistant reads the frames itself, which was the author's second method.
- `SKILL.md`: removed drawing panels with Gemini image models and the gateway keys. Panels are now made from the real stills with local filters, or drawn as SVG.
- `SKILL.md`: removed the check of panels through Gemini. The assistant looks at them, or asks the user to.
- `SKILL.md`: pitfalls that were only about the image model were removed. The storyline check, beats, narration, layout and caption rules are the author's.
- `SKILL.md`: added the one-line notice at the top.
- Added `LICENSE-UPSTREAM` and this file.

## What this copy can no longer do

- Panels are stylised frames or simple drawings, not illustrations by an image model.
- Long clips are read from sampled frames, so a very short moment can be missed.
