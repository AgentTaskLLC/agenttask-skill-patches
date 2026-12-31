#!/usr/bin/env python3
"""Step 1: measure the scene voice files listed in scenes.json.

Writes one .txt per scene into audio/scenes/. Put one MP3 per scene beside it as
{id}_{slug}.mp3, voicing exactly that scene's text (your own recording, or a voice
tool you already have). This script then measures the files and writes
vo_durations.json, the timeline anchor that build.py reads. It calls no service and
deletes nothing. Run from this project directory:

    python3 gen_vo.py

Modified by AgentTask on 2026-12-31: the cloud voice services were removed.
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SHORTS_LIMIT = 178   # seconds; YouTube Shorts and Reels stop at 3 min


def probe_duration(path: Path) -> float | None:
    """Audio length in seconds via ffprobe, or None if it can't be read."""
    try:
        r = subprocess.run(
            ["ffprobe", "-v", "error", "-show_entries", "format=duration",
             "-of", "csv=p=0", str(path)],
            capture_output=True, text=True, timeout=30)
        return round(float(r.stdout.strip()), 2)
    except (FileNotFoundError, ValueError, subprocess.TimeoutExpired):
        return None


def summarize(durations: dict, n_scenes: int, problems: list[str], hint: str) -> None:
    (HERE / "vo_durations.json").write_text(json.dumps(durations, indent=2))
    total = sum(durations.values())
    print(f"Total narration: {total:.1f}s → video ≈ {total + n_scenes * 1.2:.0f}s")
    if total + n_scenes * 1.2 > SHORTS_LIMIT:
        print("Note: over ~3 min — fine for TikTok, too long for YouTube Shorts/Reels.")
    if problems:
        print(f"Pacing flags on: {', '.join(problems)} — {hint}")
    print("Next: python3 gen_captions.py")


def measure_existing(root: Path, scenes: list, scene_dir: Path) -> None:
    """Write vo_durations.json from MP3s already on disk (no TTS call)."""
    sys.path.insert(0, str(root / "tools"))
    from pacing import pace_label

    durations, problems, unreadable = {}, [], []
    for s in scenes:
        mp3 = scene_dir / f"{s['id']}_{s['slug']}.mp3"
        dur = probe_duration(mp3)
        if dur is None:
            unreadable.append(mp3.name)
            continue
        durations[s["id"]] = dur
        wpm, label = pace_label(s["text"], dur)
        note = ""
        if label in ("fast", "slow"):
            note = f" [{label.upper()}]"
            problems.append(mp3.stem)
        print(f"  {mp3.stem}: {dur}s, {wpm if wpm is not None else '?'} wpm{note}")
    if unreadable:
        sys.exit(f"Could not read the length of: {', '.join(unreadable)}\n"
                 "Is ffprobe (FFmpeg) on PATH, and are these real MP3s?")
    summarize(durations, len(scenes), problems,
              "retake at another speed, or edit the scene text")


def find_toolkit_root() -> Path:
    import os
    env = os.environ.get("VIDEO_TOOLKIT_ROOT")
    if env and (Path(env) / "tools" / "pacing.py").exists():
        return Path(env)
    p = HERE
    for _ in range(5):
        if (p / "tools" / "pacing.py").exists():
            return p
        p = p.parent
    sys.exit("Could not find toolkit root (tools/pacing.py) above this directory.\n"
             "Projects normally live in <toolkit>/projects/; for copies elsewhere "
             "set VIDEO_TOOLKIT_ROOT=/path/to/the toolkit folder")


def main() -> None:
    for stream in (sys.stdout, sys.stderr):   # Windows consoles default to cp1252
        stream.reconfigure(encoding="utf-8", errors="replace")
    argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter).parse_args()

    root = find_toolkit_root()
    scenes = json.loads((HERE / "scenes.json").read_text(encoding="utf-8"))["scenes"]
    scene_dir = HERE / "audio" / "scenes"
    scene_dir.mkdir(parents=True, exist_ok=True)

    missing = []
    for s in scenes:
        txt = scene_dir / f"{s['id']}_{s['slug']}.txt"
        mp3 = txt.with_suffix(".mp3")
        txt.write_text(s["text"], encoding="utf-8")
        if not mp3.exists():
            missing.append(mp3)
    if missing:
        lines = "\n".join(f"  {m.name}  (text: {m.with_suffix('.txt').name})"
                          for m in missing)
        sys.exit(f"{len(missing)} scene MP3(s) missing in {scene_dir}:\n{lines}\n"
                 "Voice each one with exactly the text in its .txt file.")
    measure_existing(root, scenes, scene_dir)


if __name__ == "__main__":
    main()
