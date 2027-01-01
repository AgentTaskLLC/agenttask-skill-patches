# What AgentTask changed

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/sergebulaev/instagram-skills
- Source: https://github.com/sergebulaev/instagram-skills/tree/1f72244d5f4c1b189e2a8d545e273b41c88fa229/skills/ig-audience-insights
- Mirrored revision: 1f72244d5f4c
- Licence: MIT (copied from `LICENSE` as LICENSE-UPSTREAM)
- Date of changes: 2026-12-31

## Changes

- `SKILL.md`: removed the Apify setup, token, connector and method table. The user now supplies the posts and profile figures. Ranking, pattern and benchmark rules are the author's.
- Copied in from the same repository and revision, because the skill needs them and they were outside the folder: `lib/url_parser.py`, `references/operating-rules.md`, `references/untrusted-content.md`, `references/voice-rules.md`.
- `lib/__init__.py`: rewritten so it loads only the Instagram link reader. The posting, image and data clients were not copied.
- `references/operating-rules.md`, `references/untrusted-content.md` and other copied files: mentions of Apify, Publora and Pixfaro removed or reworded, and paths changed to this folder.
- `SKILL.md`: added the one-line notice at the top.
- Added `LICENSE-UPSTREAM` and this file.

## What this copy can no longer do

- It cannot scan a hashtag or pull a profile by itself.

## AgentTask step (added 2026-12-31)

One section, "AgentTask (optional)", was added to `SKILL.md`, after "Steps". With an AgentTask connector in the session, it offers to save the niche report as a note and to create one linked task with one subtask for each of the actions, after a search for existing ones and one question to the user. Without a connector the section is skipped. Nothing else was changed or removed for this.
