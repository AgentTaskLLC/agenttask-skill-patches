# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/Upload-Post/avatar-mix
- Source: https://github.com/Upload-Post/avatar-mix/tree/01f91ad5b0e1e16b727f72aa8480b0373828b44b/.claude/skills/avatar-mix
- Licence: MIT (full text in LICENSE-UPSTREAM)
- Date: 2026-12-31

## What changed

- `SKILL.md` (Spanish): the HeyGen avatar, voice, speech timing, music and sound search steps are replaced by the user's own recording per scene, a local transcription and the user's own audio files.
- `SKILL.md`: automatic publishing through Upload-Post removed; the assistant drafts the texts and the user posts.
- `scripts/` (seven files), `config/avatar.example.json`, `templates/`, `.gitignore`: copied from the root of the same repository, because the skill needs them and they were not in its folder. `publish.sh` and `sync_animations.py` were left out.
- `scripts/make_bg.py`: the step that fetched new animations on each run was removed. `composite.py`, `make_captions.py`, `config/avatar.example.json`, `.gitignore`: only comments and account fields changed.
- `templates/script.example.json`: two example texts reworded.
- `README.md`: deleted; it described mainly the two services.

## What this copy can no longer do

- It cannot create a talking avatar or a synthetic voice.
- It cannot search for music and sound effects or post to social networks.
