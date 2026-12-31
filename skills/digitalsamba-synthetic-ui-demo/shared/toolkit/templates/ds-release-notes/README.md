# ds-release-notes: synthetic release-notes video template

A Remotion template for Digital Samba release-notes videos in which **nothing is screen-recorded**. The product's
screens are rebuilt from its source as static React, and a scripted cursor and camera perform each release item.
Every click is a frame number, so a scene re-renders identically and is updated by editing code.

It ships as the finished build of [release 650](https://www.digitalsamba.com/release-notes/release-650) (87s, six
items). In this copy its voice files are left out, so add audio for each phrase before you render. For a new release you keep the kits, the stage, the
cards and the audio pipeline, and replace the scenes and the voice lines.

The method is the `synthetic-ui-demo` skill; this template is its release-notes shape.

## What's in it

| Path | What | Keep for the next release? |
|---|---|---|
| `src/Release.tsx` | Scene order, lengths, VO placement, SFX. Its header lists every phrase's length and start | Edit |
| `src/config.ts` | `RELEASE_NUMBER` and `RELEASE_MONTH`, shown on the title and outro cards | Edit first |
| `src/scenes/Cards.tsx` | Title card (item list), outro, scene label | Edit the item list |
| `src/scenes/*.tsx` | One file per release item: UI state, cursor path, clicks and camera as frame constants | Replace |
| `src/Stage.tsx`, `src/Cursor.tsx` | Browser window, camera keyframes, cursor (the project-local version of `lib/components` Stage) | Keep |
| `src/room/` | In-call room kit: chrome, bottom toolbar, tiles (names on hover or always), side panels, participants panel, menus, dialogs, switches, inputs, toasts, icomoon glyphs | Keep, extend |
| `src/dash/` | Dashboard kit: shell, Session details and Export, Edit room settings rows | Keep, extend |
| `src/ac/` | DS Free account-center kit: shell, nav, buttons, fields, switches, chips | Keep, extend |
| `public/people/`, `public/*.svg`, `public/banner.jpg` | FLUX.2 portraits (labelled AI-generated on screen), logos | Keep |
| `public/audio/scenes/` | Lugh's phrases: `.mp3`, `.txt`, and `.captions.json` word timings | Replace |
| `public/audio/sfx/` | click, typing, pop, chime, whoosh, reveal | Keep |

## Making the next release

Copy the template to `projects/release-<number>` (or let `/video` do it), set `RELEASE_NUMBER` and
`RELEASE_MONTH` in `src/config.ts` and the `ITEMS` list in `src/scenes/Cards.tsx`, then:

1. **Read the release notes and trace each item to code.** Send one subagent per app (`react-frontend`,
   `react-dashboard`, `react-account-center`), reading `origin/master`, to return the exact strings, control order,
   defaults and the commit for each item. Local checkouts are often stale. Never paraphrase UI text.
2. **Write one short line per item, split at sentences.** One `.txt` per phrase in `public/audio/phrases/`
   (`01a_...`, `01b_...`). Short phrases come out cleaner than paragraphs and give you the gaps.
3. **Record three takes and pick.** Save each take as MP3 beside its `.txt` in `public/audio/takes/t1`, `t2` and `t3`:
   ```bash
   python3 tools/pick_takes.py --takes-dir public/audio/takes --output public/audio/scenes --json
   python3 tools/captions.py public/audio/scenes          # word timings for click placement
   ```
4. **Build the scenes.** Copy the closest existing scene file. Lay the screen out at fixed positions on the 1440x810
   canvas, export the rects that matter, and put every cursor keyframe, click, camera move and UI state switch in
   the constants at the top. Put each click on the word that names it with `cue()` (`src/cues.ts`), and anchor the
   cursor and camera keyframes to those cues, so a re-timed phrase moves the whole scene with it;
   `src/scenes/FreeCustomLink.tsx` shows the pattern. The other 650 scenes still carry hand-set frames.
5. **Size each scene** to its phrases plus a beat and update the header comment in `Release.tsx`.
6. **Check stills before rendering.** Render a still at every click frame and tile them; a guessed coordinate is
   usually 20-50px off once the camera zooms.
7. **Render and normalise.**
   ```bash
   npm run render
   cd ../.. && python3 tools/qc.py --render projects/<name>/out/release-notes.mp4 --fix
   ```

## Run it

```bash
cp -r templates/ds-release-notes projects/release-651
cd projects/release-651   # then set RELEASE_NUMBER and RELEASE_MONTH in src/config.ts
npm install
npm run studio
npm run render
```

## What's real and what isn't

| Real (from the product code) | Invented |
|---|---|
| Layout, colours, icons, toolbar and tab order, control order | People: FLUX.2 portraits, labelled "AI-generated" on screen |
| Every UI string: labels, help text, notices, warnings | Names, emails, call details, shared content |
| Defaults and behaviour | Phone and tablet chrome (status bar, address bar) |
