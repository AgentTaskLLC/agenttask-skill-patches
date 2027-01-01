# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/AgriciDaniel/claude-seo
- Source: https://github.com/AgriciDaniel/claude-seo/tree/b209a0976b2bf5b1363c537c2505a53c2680316f/skills/seo-sitemap
- Licence: MIT (full text in LICENSE-UPSTREAM, copied from `LICENSE`)
- Date: 2026-12-31

The author does not endorse AgentTask or this copy. Nobody at AgentTask has run this skill or its scripts.

## What changed

- A one-line notice that AgentTask modified the file was added below the front matter of `SKILL.md`.
- Files the skill needs from elsewhere in the author's repository were added under `shared/`, in the same layout.
- File paths in the text were rewritten to those places. `${CLAUDE_PLUGIN_ROOT}/scripts/claude-seo` is now `shared/scripts/claude-seo`, `${CLAUDE_PLUGIN_ROOT}/skills/<name>/` and `../<name>/` are now `shared/skills/<name>/` (or this skill's own folder), and `schema/` and `extensions/<name>/docs/` are under `shared/`. Paths that start with `references/` inside a file of `shared/skills/<name>/` belong to that folder.

### Files added (13)

Copied from the same repository and commit unless the line says otherwise. A file listed under "Lines changed" was edited after copying.

| File in this copy | Original path |
|---|---|
| `shared/pyproject.toml` | `pyproject.toml` |
| `shared/requirements.txt` | `requirements.txt` |
| `shared/schema/templates.json` | `schema/templates.json` |
| `shared/scripts/claude-seo` | `scripts/claude-seo` |
| `shared/scripts/runtime.py` | `scripts/runtime.py` |
| `shared/scripts/sitemap_discovery.py` | `scripts/sitemap_discovery.py` |
| `shared/scripts/url_safety.py` | `scripts/url_safety.py` |
| `shared/skills/seo-plan/assets/agency.md` | `skills/seo-plan/assets/agency.md` |
| `shared/skills/seo-plan/assets/ecommerce.md` | `skills/seo-plan/assets/ecommerce.md` |
| `shared/skills/seo-plan/assets/generic.md` | `skills/seo-plan/assets/generic.md` |
| `shared/skills/seo-plan/assets/local-service.md` | `skills/seo-plan/assets/local-service.md` |
| `shared/skills/seo-plan/assets/publisher.md` | `skills/seo-plan/assets/publisher.md` |
| `shared/skills/seo-plan/assets/saas.md` | `skills/seo-plan/assets/saas.md` |

### Lines changed

Line numbers are those of the original file.

`SKILL.md`

- after line 15: the notice line was added
- line 24: file paths only
- line 113: file paths only

`shared/skills/seo-plan/assets/ecommerce.md`

- line 57: file paths only

`LICENSE-UPSTREAM` and this file were added. Every other file is an unchanged copy.

## What was removed

Nothing was removed.

## Needs

- Python 3.11 to 3.14. `shared/scripts/claude-seo setup` makes a private Python environment and downloads the packages in `shared/requirements.txt` and, for page rendering, Chromium. The notice in `SKILL.md` tells the assistant to ask first.
- Messages printed by the scripts may name install scripts of the author's repository that are not in this copy.
