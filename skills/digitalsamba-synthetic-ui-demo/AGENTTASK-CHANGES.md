# What AgentTask changed

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/digitalsamba/claude-code-video-toolkit
- Source: https://github.com/digitalsamba/claude-code-video-toolkit/tree/b8490b57410d042b032508fecf35c0a376584ef5/.claude/skills/synthetic-ui-demo
- Licence: MIT (LICENSE-UPSTREAM, copied from the repository root)
- Date of the changes: 2026-12-31

## Changes

- `shared/toolkit/`: added. The components, theme, reference builds and local tools the skill refers to, from the same repository and revision. Left out: the voice files and package lock of `ds-release-notes`. `public/narrator.mp4` and `public/audio/vo-full.mp3` of `ds-free-schedule-demo` are missing too, because the author's repository does not contain them.
- `SKILL.md`, step 3: making the narration with a cloud voice service was replaced with the user's own recording or a voice tool they already have.
- `shared/toolkit/tools/captions.py`: the ElevenLabs transcription engine was removed. It now transcribes on this computer with Whisper only.
- `shared/toolkit/tools/`: `contact_sheet.py`, `pick_takes.py`, `qc.py`, `sync_timing.py` and `voice_prosody.py`: only the help text with run and install commands was changed.
- `SKILL.md`: pointers to a second example, a how-to template and other skills that are not included were removed.
- `SKILL.md`: a paragraph added at the top on where the files are and what to ask before installing; a note added that the narrator clip is not included.
- `shared/toolkit/templates/ds-release-notes/README.md`: the sections on 3D shots with Blender, on the author's cloned voice and on the author's private briefs were removed; the voice step now asks for recorded takes; it says the voice files are left out.
- `shared/toolkit/templates/ds-release-notes/NOTES.md`: says that audio must be added before rendering, and no longer points to the author's voice reference clips.
- `shared/toolkit/examples/ds-free-schedule-demo/README.md` and `NOTES.md`: say that the narrator clip is not included and what to do about it; the command that made it with a cloud service was removed.
- `shared/toolkit/`: run commands use `python3` instead of the author's `uv` project, and a short `requirements.txt` was added. The two build notes were renamed from `CLAUDE.md` to `NOTES.md`.
- `SKILL.md`: one line added at the top that says this copy was modified.
- `LICENSE-UPSTREAM` and `AGENTTASK-CHANGES.md`: added.

## What this copy can no longer do

- It does not generate a voice, a talking presenter or portraits.
- The included release-notes build has no voice files, so it does not render until you add audio.
- The included schedule-a-call build has no narrator clip, so it does not render until you remove the `NarratorTile` or add a clip.
