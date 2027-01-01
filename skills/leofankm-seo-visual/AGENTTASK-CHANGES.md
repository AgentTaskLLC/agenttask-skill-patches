# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/leofankm/claude-seo-skill
- Source: https://github.com/leofankm/claude-seo-skill/tree/6b3facfe5c049fe7deb0d2b4d950482783252e75/skills/seo-visual
- Licence: MIT (full text in LICENSE-UPSTREAM, copied from `LICENSE`)
- Date: 2026-12-31

The author does not endorse AgentTask or this copy. Nobody at AgentTask has run this skill or its scripts.

## What changed

- A one-line notice that AgentTask modified the file was added below the front matter of `SKILL.md`.
- The screenshot script was added under `shared/` and its path in the text was rewritten.

### Files added (1)

Copied from the same repository and commit unless the line says otherwise. A file listed under "Lines changed" was edited after copying.

| File in this copy | Original path |
|---|---|
| `shared/skills/seo/scripts/capture_screenshot.py` | `skills/seo/scripts/capture_screenshot.py` |

### Lines changed

Line numbers are those of the original file.

`SKILL.md`

- after line 9: the notice line was added
- line 22:

  ````text
  - Use `scripts/capture_screenshot.py` for automated capture.
  + Use `shared/skills/seo/scripts/capture_screenshot.py` for automated capture.
  ````


`LICENSE-UPSTREAM` and this file were added. Every other file is an unchanged copy.

## What was removed

Nothing was removed.

## Needs

- Python with `playwright` and Chromium. The user installs these.
- The script opens the web page you name.
- Parts of this repository resemble AgriciDaniel/claude-seo, which is also under the MIT licence.
