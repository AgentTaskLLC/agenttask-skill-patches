# What AgentTask changed

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/digitalsamba/claude-code-video-toolkit
- Source: https://github.com/digitalsamba/claude-code-video-toolkit/tree/b8490b57410d042b032508fecf35c0a376584ef5/skills/video-toolkit
- Licence: MIT (LICENSE-UPSTREAM, copied from the repository root)
- Date of the changes: 2026-12-31

## Changes

- `SKILL.md`: rewritten as a shorter local edition. The one-command video job, and the voice, image, clip, music, talking-head, upload and cloud storage sections were removed because they need Modal, RunPod, ElevenLabs, 60db, Ideogram, Cloudflare R2 or YouTube accounts. The script advice, checks and commands kept are the author's.
- `shared/toolkit/`: added. One template and the tools that run on this computer, from the same repository and revision.
- `shared/toolkit/templates/concept-explainer-short/gen_vo.py`: the call to the cloud voice tool was removed; it measures the user's own recordings. `config.json`, `scenes.json` and `README.md` match.
- `shared/toolkit/tools/captions.py`: the ElevenLabs transcription engine was removed. It now transcribes on this computer with Whisper only.
- `shared/toolkit/`: run commands use `python3` instead of the author's `uv` project, and a short `requirements.txt` was added.
- `SKILL.md`: one line added at the top that says this copy was modified.
- `LICENSE-UPSTREAM` and `AGENTTASK-CHANGES.md`: added.

## What this copy can no longer do

- It does not generate a voice, images, video clips, music or talking presenters, and it does not upload to YouTube.
- The unattended one-command job is gone; the assistant runs the steps.
- 3D, Manim and Remotion routes are not included; see the author's repository for those.
