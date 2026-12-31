---
name: drawing-video
description: "Turn a short video into a narrated comic strip. Use when the user uploads a video (.mov/.mp4/etc.) and asks to make a comic from it, narrate it, draw it, Attenborough it, storyboard the clip, or otherwise wants a stills-plus-narration comic strip derived from footage. Covers probing and extracting frames, GROUNDING the actual storyline by reading frames, composing narration in a chosen voice, making comic panels from the real stills, QA-ing the panels, and compositing a titled strip. Do NOT use for plain video transcoding or trimming or for original illustration from a text prompt."
metadata:
  version: 1.1.1
---

> Modified by AgentTask on 2026-12-31: removed Google Gemini and Cloudflare; panels are made on your computer from the real frames. See AGENTTASK-CHANGES.md.

# drawing-video

Footage in, narrated comic strip out. Five stages: **probe → ground → narrate → draw → QA/compose**. The hard part is not the drawing; it is not lying about what the footage shows. One stage is a gate.

Requires: ffmpeg, and Python with Pillow (PIL). Everything runs on this computer; no frame is sent to an outside service.

---

## Stage 0 — Probe & extract frames

```bash
ffprobe -v quiet -show_entries format=duration -of csv=p=0 in.mov
mkdir -p frames
ffmpeg -v error -i in.mov -vf "fps=1,scale=640:-1" frames/f_%03d.png   # 1/sec, downscaled
```

Keep full-resolution stills too — the panels are made from them.
For a subject hidden in clutter, pull a few full-res frames at specific timestamps:
`ffmpeg -v error -ss 11 -i in.mov -frames:v 1 hr.png`.

---

## Stage 1 — GROUND THE STORYLINE (the gate)

**Never narrate a scene whose subjects and action you have not confirmed from the footage.** Thumbnail-sized frames read poorly: one pass built an entire "indoor cyclist in a garage" storyline for a video that was actually a leashed dog watching a deer — no bicycle in any frame, the leash visible in four — then drew it. A wrong storyline launders a hallucination into finished art. The absence of a clear read is not license to invent a vivid one.

### Read the frames yourself

Build a contact sheet (`PIL` grid of `frames/*.png`), then **view enough full-resolution frames to name every subject and the action out loud** before writing a word of narration. If you cannot tell what a shape is, extract a higher-res crop at that timestamp and look again. Do not proceed on a guess.

Either way, end Stage 1 with one plain paragraph: subjects, setting, arc. If the user has already told you the storyline, that paragraph is authority — use it verbatim and skip re-derivation.

---

## Stage 2 — Beats & narration

**Let the video decide the panel count.** Break the clip into its natural beats — the distinct moments the story actually has — and make one panel per beat. Do NOT default to four or to a 2×2 grid. A 12-second perch-and-glide is three beats (sentinel → launch → glide); a busier clip may be five or six. Fewer, larger panels for a slow arc; more, tighter panels for rapid action. A hardcoded 2×2 four-panel default is wrong — layout must fit the footage.

Write one short caption per beat, in the requested voice (David Attenborough hushed-drama is the common ask; dial the stakes above what the mundane footage deserves). Captions must be short enough to render legibly in a box — one or two sentences.

Keep a **character/setting bible** in one line: the exact look of each recurring subject (breed/colour, leash colour, the woods, the light). Check every panel against it so the panels stay consistent.

---

## Stage 3 — Design the page, then draw the panels

**Division of labour (the default):** *you* design the page, and the real stills carry the picture. Design a bespoke layout that fits the story — panel count from Stage 2, panel sizes and arrangement chosen to serve the arc (a splash panel for the climax; a tall panel for a vertical action; a downward stack for a descent; growing panels to build drama). Assign each panel a target **aspect ratio**. Then make each panel from its still *at that aspect ratio*, and composite the panels into the layout you designed (PIL). This beats a rigid uniform grid.

- Crop each still to its panel's aspect ratio, keeping the subject in frame.
- Composite with **cover-fit** (resize to fill the box, centre-crop) so a slightly-off aspect still fills its box cleanly. Design boxes at each panel's target aspect to minimise cropping.

Ways to make a panel, in order of preference:

1. **Stylised still.** Turn the still into a comic-like image with PIL or ffmpeg filters: smooth it, reduce the colours (posterise), then lay dark edge lines over it. This keeps the panel faithful to the footage.
2. **Drawn panel.** For a simple scene, draw it as SVG from what the still shows. Say that it is a simplified drawing.
3. **The assistant's own image tool**, only if it has one and the user agrees to use it for these frames.

Rules for every panel, each guarding against a defect the author saw:

1. **Anchor every panel to a real still.** Never add a subject, prop or action that the footage does not show.
2. **Keep continuity.** Use the same colour treatment and line weight on all panels, and check them against the character/setting bible.
3. **Lock the caption box.** Draw ONE caption box with PIL containing EXACTLY the caption text and nothing else.

---

## Stage 4 — QA, then compose

**QA before shipping — do not present unseen panels.** Look at every panel. If images cannot be viewed in this session, say so and ask the user to check them.

Check per panel: subjects match the grounded storyline, setting/subject consistent across panels, captions verbatim with **no stray text and no doubled words**, nothing important cropped out. Redo only the panels that fail.

**Compose** with PIL into the layout you designed in Stage 3. Draw one identical border on all panels. Cover-fit each panel into its designed box, add a title band, save the strip in the working folder, and show it to the user.

---

## Pitfall summary

- Confabulated the storyline from thumbnails → **Stage 1 gate; read full-resolution frames**.
- Drew something the footage does not show → **anchor to real stills**.
- Panels looked like different comics → **one treatment and one border for all**.
- Shipped a panel nobody looked at → **view every panel, or ask the user to**.
- Hardcoded a 2×2 four-panel layout → **derive panel count from the beats; design the layout to fit the story**.
- Doubled a word in a caption ("and and") → **QA captions for doubled words, not just stray text**.
