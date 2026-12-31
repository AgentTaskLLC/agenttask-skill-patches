# What AgentTask changed

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/sergebulaev/instagram-skills
- Source: https://github.com/sergebulaev/instagram-skills/tree/1f72244d5f4c1b189e2a8d545e273b41c88fa229/skills/ig-humanizer
- Mirrored revision: 1f72244d5f4c
- Licence: MIT (copied from `LICENSE` as LICENSE-UPSTREAM)
- Date of changes: 2026-12-31

## Changes

- `sub-skills/illustration.md`: deleted. It only described making images with Pixfaro.
- `sub-skills/learn-from-edits.md`: the author pastes the published text; fetching it from Publora was removed.
- `sub-skills/voice-profile.md`: removed reading past posts through Apify. Pasted samples were already the normal route.
- Copied in from the same repository and revision, because the skill needs them and they were outside the folder: `lib/grounding.py`, `lib/judge.py`, `lib/memory.py`, `lib/url_parser.py`, `lib/voice_stats.py`, `memory.example/README.md`, `memory.example/choices.md`, `memory.example/gold/README.md`, `memory.example/profile.md`, `memory.example/rubric.md`, `references/algorithm-heuristics.md`, `references/hashtag-strategy.md`, `references/hook-formulas.md`, `references/memory.md`, `references/operating-rules.md`, `references/source-grounding.md`, `references/untrusted-content.md`, `references/voice-profile.md`, `references/voice-rules.md`, `scripts/judge.py`, `scripts/memory.py`, `scripts/voice_stats.py`.
- `lib/__init__.py`: rewritten so it loads only the Instagram link reader. The posting, image and data clients were not copied.
- `references/operating-rules.md`, `references/untrusted-content.md` and other copied files: mentions of Apify, Publora and Pixfaro removed or reworded, and paths changed to this folder.
- `SKILL.md`: added the one-line notice at the top.
- Added `LICENSE-UPSTREAM` and this file.

## What this copy can no longer do

- It cannot fetch published posts or make images.
