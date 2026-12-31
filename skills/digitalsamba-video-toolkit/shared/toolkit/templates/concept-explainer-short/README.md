# concept-explainer-short

A **concept explainer** template, 9:16 vertical by default (TikTok / Reels / YouTube Shorts)
or 16:9 landscape by config — see "Formats" below, built from your own voice, pictures and clips and composed with a single Python
build (no Remotion/Node). One concept, hook → explanation → payoff → CTA, with
big burned karaoke captions for sound-off viewing.

Everything is driven by **`scenes.json`**: each scene is narration text plus a
visual asset. The pipeline turns that and your scene recordings into
word-perfect caption timing, and an audio-anchored composite where timing drift
is impossible.

```
scenes.json ──► gen_vo.py ──► gen_captions.py ──► build.py ──► out/short.mp4
                  │                │
                  ▼                ▼
        audio/scenes/*.mp3   captions/words_*.json
        vo_durations.json
```

## Quick start

```bash
cp -r templates/concept-explainer-short projects/my-short
cd projects/my-short

# 0. Renders immediately — placeholder cards, estimated timing, silent
python3 build.py

# 1. Write your scenes (see scenes.json for the example)
# 2. Add the visuals (see "Visuals" below)
# 3. Put your scene MP3s in audio/scenes/, then captions → final render (from the project dir)
python3 gen_vo.py
python3 gen_captions.py        # needs: pip install openai-whisper
python3 build.py
```

## scenes.json

```json
{
  "title": "Why Is the Sky Blue?",
  "scenes": [
    { "id": "01", "slug": "hook", "visual": "clip",
      "asset": "clips/01_hook.mp4",
      "text": "Look up on a clear day..." }
  ]
}
```

- `text` — the narration, verbatim. Captions burn *this* text (whisper only
  provides timing), so write it exactly as it should appear.
- `asset` — relative path; the extension decides the treatment:
  image → slow Ken Burns zoom, video → boomerang loop cut to the scene,
  missing → gradient placeholder (so you can render at any stage).
- `visual` — documentation of intent (`card` / `clip`); build.py goes by
  the asset extension.

**Pacing budget:** narration ÷ 2.4 ≈ seconds per scene. A 60s short is
~140 words total; the 4-scene example is ~45s. Keep the hook under 3 seconds
of setup. Platform limits: YouTube Shorts ≤ 3 min, Reels ≤ 3 min,
TikTok ≤ 10 min — gen_vo.py and build.py print a warning past 3 minutes.

## Formats

`config.json → format` is the canvas. The build adapts to any size (placeholder cards,
Ken Burns, boomerang loops and captions are all computed from it), so 16:9 is a config
change, not a different template:

```json
"format":   { "width": 1920, "height": 1080, "fps": 30 },
"captions": { "y": 900, "size": 64, "maxWords": 4, "maxChars": 30, ... }
```

Prepare assets at the matching size.

## Visuals

Save them into the project's `images/` and `clips/`: the user's own photos and clips, or cards the
assistant draws as SVG and exports as PNG. An optional music bed goes in `audio/music.mp3` (looped and
ducked automatically if present); use a track the user has the right to use.

Alternate cards and motion so the viewer gets a pattern interrupt every
~15 seconds.

## Voice

Put `audio/scenes/{id}_{slug}.mp3` per scene, voiced from exactly that scene's text (gen_vo.py writes it
to the matching `.txt`). gen_vo.py names any missing files and writes `vo_durations.json` from their real
lengths.

## Title and headline overlays

`scenes.json` may carry a top-level `"titleCard": {"text": "...", "seconds": 2.8}` and, per scene,
`"overlay": {"headline": "...", "subline": "..."}`. The build animates them in (slide up and fade,
an accent bar drawing across, the subline following) in the upper half of the frame, clear of the
caption band. With `timing.startPad` at 0 the first scene is on screen from frame 0, so the
Shorts/Reels cover is never black.

## Captions

Karaoke pills, 1–3 words at a time, timed from whisper word timestamps but
**force-aligned to your script text** so they're word-perfect. Tune position,
size, and chunking in `config.json → captions`; defaults clear platform UI and
the bottom rows of list cards. Set `enabled: false` to skip.

`whisperModel: "auto"` (the default) uses whisper's `turbo` (large-v3-turbo,
~6GB VRAM; needs openai-whisper ≥ 20240930) when CUDA is available and `base`
on CPU. Set an explicit name (`"base"`, `"small"`, `"turbo"`, …) to override —
e.g. `"base"` on a GPU with less than ~6GB. Only timing comes from whisper, so
a bigger model buys tighter word boundaries, not different caption text.

`language` is the narration's whisper code (`"en"` by default, `"de"` for
German, and so on). Set it to the language you narrate in, or word timings drift.

## Re-rendering

Everything is idempotent and cached. After script edits replace the scene recordings,
then run `gen_vo.py` and `gen_captions.py` again, or just `build.py` after swapping an
asset or tweaking config. Timeline math always re-derives from
`vo_durations.json` — there is nothing to manually re-time.
