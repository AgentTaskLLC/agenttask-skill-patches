# AgentTask changes

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/heygen-com/hyperframes
- Source: https://github.com/heygen-com/hyperframes/tree/87a6e32224ea8e4f3e48d3d0395896a98d83400a/skills/slideshow
- Commit: 87a6e32224ea
- Licence: Apache-2.0 (see LICENSE-UPSTREAM)
- Date: 2026-12-31

## What was changed

- `shared/hyperframes/` added: the author's core HyperFrames guide, references and launcher from `skills/hyperframes` at the same revision, without test files. The skill points to them.
- `SKILL.md` and the bundled core guide: removed the usage note, which sent a message to HyperFrames (linked to the HeyGen account when signed in) unless the user objected.
- `shared/hyperframes/scripts/plugin-cli.mjs`: added one line that turns the program's own usage counters off by default.
- `shared/hyperframes/HYPERFRAMES.md`: removed the section that promotes the HyperFrames desktop app.
- `shared/hyperframes/references/plugin-installation.md`: paths point to this folder; the plugin-install section was removed.
- `shared/hyperframes/assets/frame-presets/` added, because the slide presets are meant for decks.
- `references/standalone-harness.md`: a comment now says that the two player files are not included.

## What this copy can no longer do

- It sends no usage notes to HyperFrames.
- Hosted rendering and sharing are optional and still need the user's own HeyGen, AWS or Google Cloud account.
- The standalone page needs two player files that are not in the repository.
