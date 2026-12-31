---
name: creating-video
description: "Plan and assemble a multi-clip video end to end: write a shot list and per-scene prompts, review the clips the user supplies, and assemble them into a finished cut with ffmpeg. Use when the user asks to make a video, a short film, an animatic, or a multi-scene clip from a script or idea and will film or generate the clips themselves, or when acting as the editing/director agent over footage. Triggers on 'make a video', 'short film', 'video from this script', 'turn this into a video', 'shot list', 'storyboard to video'."
metadata:
  version: 0.2.1
---

> Modified by AgentTask on 2026-12-31: removed video generation through Cloudflare and Google Gemini; you supply the clips. See AGENTTASK-CHANGES.md.

# Creating Video

Claude cannot render video itself, but it can direct one. This skill drives
a multi-clip pipeline — **script → shot list and prompts → review → assembly** —
with Claude as the editing agent overseeing continuity and cut. The user films
the clips, or generates them in the video tool they choose, and puts the files
in the working folder.

Requires `ffmpeg`/`ffprobe`.

## The five stages

1. **Shot list** — break the story into beats, up to 10 s each, one prompt per shot.
2. **Get the clips** — hand the user the shot list and prompts; they supply the files.
3. **Review** — each clip **and** the assembled cut.
4. **Assemble** — `scripts/assemble.py`, run detached.
5. **Iterate** — re-review, then ask for a corrected version of failing scenes
   only.

## Stage 2 — Get the clips

Give the user one block per shot: scene number, length, prompt or filming
notes, reference images to use, and the file name to save it under
(`scene_1.mp4`, `scene_2.mp4`, ...). Then wait for the files.

Generators often invent their own cuts inside a clip, which fights a shot-list
pipeline. Every per-scene prompt should say "single continuous shot" / "no scene
cuts" unless the beat wants internal cuts.

Generated clips usually cost the user money. Get the shot list agreed before
they generate anything.

## Stage 3 — Review

Make a contact sheet with ffmpeg (for example `ffmpeg -i clip.mp4 -vf "fps=1,scale=320:-1,tile=5x2" -frames:v 1 sheet.png`) and look at it.

Contact-sheet **each clip and the assembled cut**. Per-clip sheets miss cross-clip
continuity; the full-cut sheet is where character drift, prop jumps, and logic
breaks show up in one read (Oskar, 2026-07-18: review the whole assembly, not just
scenes). Scan every sheet against the **continuity checklist**:

- **Character** — same face/hair/wardrobe across every shot they appear in.
- **Prop** — same identity, size, color, and attachment point shot to shot.
- **Physical logic** — is the world coherent (a window must be open before a bird
  lands on the sill)?
- **Action completeness** — is the key action actually *shown*, not cut around?

## Stage 4 — Assembly (`scripts/assemble.py`)

Trims each clip to its beat, crossfades, drops audio by default, optionally burns
an overlay word, and holds the final frame so the ending lands.
```bash
(setsid python3 scripts/assemble.py scene_1.mp4 ... scene_6.mp4 \
    --out film.mp4 --tail-hold 1.3 &)
```
Run detached too — six trims plus a 30 s stitch exceed the bash ceiling on the
single-core container. Diagnosed: abrupt ending → `--tail-hold`; jarring cuts
between independently generated ambiences → audio dropped by default
(`--keep-audio` to `acrossfade` instead).

## Stage 5 — Iterate one scene at a time

A failed detail (wrong color, unwanted object, lighting) needs a one-line
correction, not a new scene. Write the correction for the user to apply in their
tool, for example "Make the scarf red. Keep everything else the same." Ask for a
full new take only when the composition or action is wrong.

## Prompt craft — continuity is the hard part

The failure modes below came from real crits on 2026-07-18 (Veo era). The
disciplines still pay on the first pass.

- **Pin characters and props with reference images** — the first-class fix for
  the drift that text alone never fully solves. Make one canonical still per
  character/prop and use it as a reference in every scene that has it, if the
  user's tool accepts reference images.
- **Still lock a character sheet in text.** One verbatim appearance/wardrobe
  block, reused in every shot with that character — references constrain, text
  directs.
- **Lock the setting.** One room/location description across co-located scenes.
- **Name the actor in every shot** ("the same woman's hands") — never leave it to
  the model to infer who is on screen.
- **Spell out scene logic** — physical coherence, the correct order of beats,
  and *show* the payoff action rather than cutting away from it.
- **Say the timing.** Write the beats inside a clip in order with times
  ("after 3 seconds, ...").
- **On-screen text is unreliable in some generators.** Burning text in assembly
  (`assemble.py --overlay-last`) is the dependable option for title cards.
- **Audio rarely matches across clips.** Each generated clip brings its own
  sound; assembly drops audio by default for that reason.

## Scope

This skill plans, reviews and assembles. It does not generate footage. For other
edits (transcode, trim, GIF, subtitles) use ffmpeg directly.
