# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/AgriciDaniel/claude-seo
- Source: https://github.com/AgriciDaniel/claude-seo/tree/b209a0976b2bf5b1363c537c2505a53c2680316f/skills/seo-page
- Licence: MIT (full text in LICENSE-UPSTREAM, copied from `LICENSE`)
- Date: 2026-12-31

The author does not endorse AgentTask or this copy. Nobody at AgentTask has run this skill or its scripts.

## What changed

- A one-line notice that AgentTask modified the file was added below the front matter of `SKILL.md`.
- Files the skill needs from elsewhere in the author's repository were added under `shared/`, in the same layout.
- File paths in the text were rewritten to those places. `${CLAUDE_PLUGIN_ROOT}/scripts/claude-seo` is now `shared/scripts/claude-seo`, `${CLAUDE_PLUGIN_ROOT}/skills/<name>/` and `../<name>/` are now `shared/skills/<name>/` (or this skill's own folder), and `schema/` and `extensions/<name>/docs/` are under `shared/`. Paths that start with `references/` inside a file of `shared/skills/<name>/` belong to that folder.

### Files added (12)

Copied from the same repository and commit unless the line says otherwise. A file listed under "Lines changed" was edited after copying.

| File in this copy | Original path |
|---|---|
| `shared/pyproject.toml` | `pyproject.toml` |
| `shared/requirements.txt` | `requirements.txt` |
| `shared/scripts/browser_proxy.py` | `scripts/browser_proxy.py` |
| `shared/scripts/claude-seo` | `scripts/claude-seo` |
| `shared/scripts/fetch_page.py` | `scripts/fetch_page.py` |
| `shared/scripts/metadata_template.py` | `scripts/metadata_template.py` |
| `shared/scripts/page_checks.py` | `scripts/page_checks.py` |
| `shared/scripts/parse_html.py` | `scripts/parse_html.py` |
| `shared/scripts/render_page.py` | `scripts/render_page.py` |
| `shared/scripts/runtime.py` | `scripts/runtime.py` |
| `shared/scripts/url_safety.py` | `scripts/url_safety.py` |
| `shared/skills/seo/references/quality-gates.md` | `skills/seo/references/quality-gates.md` |

### Lines changed

Line numbers are those of the original file.

`SKILL.md`

- after line 14: the notice line was added
- line 22: file paths only
- line 26: file paths only
- line 29: file paths only
- line 66:

  ````text
  - - The length thresholds (`thresholds`, from quality-gates.md) are
  + - The length thresholds (`thresholds`, from `shared/skills/seo/references/quality-gates.md`) are
  ````

- line 73:

  ````text
  -   page type minimum in quality-gates.md yourself.
  +   page type minimum in `shared/skills/seo/references/quality-gates.md` yourself.
  ````

- lines 83-84:

  ````text
  - - Title tag: 30-60 characters (see quality-gates.md), includes primary keyword, unique
  - - Meta description: 120-160 characters (see quality-gates.md), compelling, includes keyword
  + - Title tag: 30-60 characters (see `shared/skills/seo/references/quality-gates.md`), includes primary keyword, unique
  + - Meta description: 120-160 characters (see `shared/skills/seo/references/quality-gates.md`), compelling, includes keyword
  ````

- line 86: file paths only
- line 99:

  ````text
  - - Word count vs page type minimums (see quality-gates.md)
  + - Word count vs page type minimums (see `shared/skills/seo/references/quality-gates.md`)
  ````

- line 123: file paths only

`shared/skills/seo/references/quality-gates.md`

- line 110: file paths only

`LICENSE-UPSTREAM` and this file were added. Every other file is an unchanged copy.

## What was removed

Nothing was removed.

## Needs

- Python 3.11 to 3.14. `shared/scripts/claude-seo setup` makes a private Python environment and downloads the packages in `shared/requirements.txt` and, for page rendering, Chromium. The notice in `SKILL.md` tells the assistant to ask first.
- The scripts open the web pages you name.
- Messages printed by the scripts may name install scripts of the author's repository that are not in this copy.
