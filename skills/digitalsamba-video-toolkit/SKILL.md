---
name: video_toolkit
description: Make short explainer videos and repurpose existing ones on this computer with agent-video-toolkit's local tools. Builds a captioned explainer from scene texts, the user's own narration, photos and clips; also cuts vertical versions, highlight reels, subtitles, chart videos and quality checks. Use when someone wants an explainer short, captions or subtitles, a vertical cut-down, a highlight reel, a data chart video, or a check of a finished render.
metadata:
  openclaw:
    emoji: "🎬"
    skillKey: "video-toolkit"
    os: ["darwin", "linux", "win32"]
    requires:
      bins: ["python3", "ffmpeg"]
---

> Modified by AgentTask on 2026-12-31: the paid and cloud services for voice, images, clips, music and uploads were removed; the local tools are now included. See AGENTTASK-CHANGES.md.

# Video Toolkit (local edition)

Turn a brief into a finished MP4 with the local parts of [agent-video-toolkit](https://github.com/digitalsamba/agent-video-toolkit)
by Digital Samba. They are in `shared/toolkit/` beside this file. Nothing here calls a paid or cloud service: the
user brings the narration, photos, clips and music.

## Set up

1. Copy `shared/toolkit/` into the user's working folder. Every command below runs **from that copied folder**, the
   toolkit root.
2. Check for `python3` (3.10 or newer) and `ffmpeg`. The Python packages are in `requirements.txt`. Ask the user before
   installing anything. `openai-whisper` is a large install and downloads its speech model once; it is needed only for
   captions and transcripts.

## What it can make: pick a route first

| The user asks for | Route |
|---|---|
| A short explainer on a topic (Shorts, Reels, a 16:9 explainer) from a brief | `templates/concept-explainer-short` |
| A data story: a number or a trend as a line or bar chart video | `tools/data_video.py` with a CSV or JSON spec |
| A vertical, square or portrait cut of a finished video | `tools/cutdown.py` |
| A highlight reel from a long recording | `tools/highlights.py`, then `tools/cutdown.py --segment` |
| Subtitles or word captions | `tools/captions.py` |
| A check of a finished video | `tools/qc.py --render`, `tools/contact_sheet.py` |

## An explainer from a brief

```bash
mkdir -p projects && cp -r templates/concept-explainer-short projects/my-short
cd projects/my-short
python3 build.py          # renders at once: placeholder cards, estimated timing, silent
```

1. **Write `scenes.json`: you are the writer.** A list of scenes, each with narration text and one visual. Budget about
   2.4 words a second of narration; a 45 s video is ~100 words in 3 to 5 scenes. Scene 1 must hook in one sentence.
   Scene N is the call to action. Captions are burned from the script text, so write every scene exactly as it should
   appear.
2. **Check the copy:** `python3 tools/copy_lint.py --text "..."` from the toolkit root flags dashes and stock phrasing.
   Show the user the script and wait for their yes before they record.
3. **Visuals:** the user's own photos and clips, or cards you draw as SVG and export as PNG. One headline (under 6 words)
   and one object per card; keep the bottom fifth empty because the burned captions sit there. Alternate motion and
   cards so there is a pattern interrupt every ~15 s.
4. **Voice:** run `python3 gen_vo.py`. It writes each scene's text to `audio/scenes/<id>_<slug>.txt` and lists the MP3s it
   needs. The user records them, or makes them with a voice tool they already have. Run it again to measure them.
5. **Captions and build:** `python3 gen_captions.py`, then `python3 build.py`. The video is `out/short.mp4`.
6. **Look before you deliver:** run the checks below, open the contact sheet, and look for caption collisions, asset
   crops and placeholder cards left in. If a scene's text changes, replace its recording and run steps 4 and 5 again.

The template's `README.md` covers formats (9:16 or 16:9), title cards, headline overlays, captions and music.

## QC, captions, cut-downs

```bash
python3 tools/qc.py --project projects/my-video                  # assets, timing, pacing, loudness
python3 tools/qc.py --render out/video.mp4 --fix                  # -14 LUFS, writes video.loudnorm.mp4; frame checks
python3 tools/contact_sheet.py out/video.mp4                      # one frame per scene, to look at before delivering
python3 tools/captions.py public/audio/scenes --srt --vtt        # word captions aligned to the script .txt, and subtitle files
python3 tools/captions.py talk.captions.json --srt --cue-style reading --language en  # wrapped cues, none gone before it can be read
python3 tools/cutdown.py --input out/video.mp4 --platform shorts  # 16:9 -> 9:16, blur-fit
python3 tools/cutdown.py --input talk.mp4 --platform shorts --mode track   # follow one face (needs OpenCV)
python3 tools/highlights.py --video talk.mp4 --transcript words.json --seconds 45 --output reel.mp4 --save-plan edit.json
                                                                 # final takes; the plan's cutdownArgs feed cutdown.py
```

Run `qc.py --render` before every delivery: the template mixes voice and music without normalising, and
YouTube turns quiet audio down, never up. It exits 1 on errors (cut-off narration, silent track); a video that is
silent on purpose passes with `--allow-silent`. `--help` on any tool is its full interface.

## Music and takes

`python3 tools/pick_music.py bg_*.mp3 --target 45 --under voice --pick bg.mp3 --json` measures the user's candidate tracks
and says why one fits; it can't listen, and good takes often tie. With a person in the loop, render the video once
without music and let them watch each take under it:

```bash
python3 tools/audition.py --video out/video.nomusic.mp4 --music bg_*.mp3 --volume 0.15 --fade-out 1.5 \
    --recommend --under voice    # -> out/audition/video.bg_1.mp4 ..., each normalised to -14 LUFS
```

With several recordings of the same lines, `tools/pick_takes.py` chooses each sentence by pace and pitch spread.

## Error recovery

| Problem | Fix |
|---|---|
| `No module named ...` | Ask the user, then install that package from `requirements.txt` |
| `scene MP3(s) missing` | The user still has to voice the named scenes |
| Captions missing from a video | Whisper is not installed; the build renders without them |
