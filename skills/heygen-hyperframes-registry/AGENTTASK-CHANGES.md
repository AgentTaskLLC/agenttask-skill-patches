# AgentTask changes

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/heygen-com/hyperframes
- Source: https://github.com/heygen-com/hyperframes/tree/87a6e32224ea8e4f3e48d3d0395896a98d83400a/skills/hyperframes-registry
- Commit: 87a6e32224ea
- Licence: Apache-2.0 (see LICENSE-UPSTREAM)
- Date: 2026-12-31

## What was changed

- `shared/hyperframes/` added: the author's core HyperFrames guide, references and launcher from `skills/hyperframes` at the same revision, without test files. The skill points to them. `HYPERFRAMES.md` is the author's `SKILL.md` under a new name, without its front matter.
- `SKILL.md` and the bundled core guide: removed the usage note, which sent a message to HyperFrames (linked to the HeyGen account when signed in) unless the user objected.
- `shared/hyperframes/scripts/plugin-cli.mjs`: added one line that turns the program's own usage counters off by default.
- `shared/hyperframes/HYPERFRAMES.md`: removed the section that promotes the HyperFrames desktop app.
- `shared/hyperframes/references/plugin-installation.md`: paths point to this folder; the plugin-install section was removed.
- `shared/hyperframes/references/skill-lifecycle.md`: launcher paths point to this folder.
- `shared/hyperframes/references/look.md`: the slide-deck presets (about 1 MB) are not bundled, and their section says so.
- `SKILL.md` and `references/search.md`: a search that finds nothing is told to the user instead of being reported to HyperFrames. The "report what the catalog does not have" section of `references/search.md` was replaced; its text on an unreachable registry is kept.
- `SKILL.md`: one line added at the top that says this copy was modified.
- `LICENSE-UPSTREAM` and `AGENTTASK-CHANGES.md`: added.

## What this copy can no longer do

- It sends no usage notes to HyperFrames.
- Hosted rendering and sharing are optional and still need the user's own HeyGen, AWS or Google Cloud account.
- It no longer reports catalog gaps by itself.
