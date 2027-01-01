# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/AgriciDaniel/claude-seo
- Source: https://github.com/AgriciDaniel/claude-seo/tree/b209a0976b2bf5b1363c537c2505a53c2680316f/skills/seo-google
- Licence: MIT (full text in LICENSE-UPSTREAM, copied from `LICENSE`)
- Date: 2026-12-31

The author does not endorse AgentTask or this copy. Nobody at AgentTask has run this skill or its scripts.

## What changed

- A one-line notice that AgentTask modified the file was added below the front matter of `SKILL.md`.
- Files the skill needs from elsewhere in the author's repository were added under `shared/`, in the same layout.
- File paths in the text were rewritten to those places. `${CLAUDE_PLUGIN_ROOT}/scripts/claude-seo` is now `shared/scripts/claude-seo`, `${CLAUDE_PLUGIN_ROOT}/skills/<name>/` and `../<name>/` are now `shared/skills/<name>/` (or this skill's own folder), and `schema/` and `extensions/<name>/docs/` are under `shared/`. Paths that start with `references/` inside a file of `shared/skills/<name>/` belong to that folder.

### Files added (19)

Copied from the same repository and commit unless the line says otherwise. A file listed under "Lines changed" was edited after copying.

| File in this copy | Original path |
|---|---|
| `shared/pyproject.toml` | `pyproject.toml` |
| `shared/requirements.txt` | `requirements.txt` |
| `shared/scripts/claude-seo` | `scripts/claude-seo` |
| `shared/scripts/crux_history.py` | `scripts/crux_history.py` |
| `shared/scripts/ga4_report.py` | `scripts/ga4_report.py` |
| `shared/scripts/google_auth.py` | `scripts/google_auth.py` |
| `shared/scripts/google_properties.py` | `scripts/google_properties.py` |
| `shared/scripts/google_report.py` | `scripts/google_report.py` |
| `shared/scripts/gsc_inspect.py` | `scripts/gsc_inspect.py` |
| `shared/scripts/gsc_query.py` | `scripts/gsc_query.py` |
| `shared/scripts/indexing_notify.py` | `scripts/indexing_notify.py` |
| `shared/scripts/keyword_planner.py` | `scripts/keyword_planner.py` |
| `shared/scripts/nlp_analyze.py` | `scripts/nlp_analyze.py` |
| `shared/scripts/pagespeed_check.py` | `scripts/pagespeed_check.py` |
| `shared/scripts/profile_paths.py` | `scripts/profile_paths.py` |
| `shared/scripts/runtime.py` | `scripts/runtime.py` |
| `shared/scripts/url_safety.py` | `scripts/url_safety.py` |
| `shared/scripts/validate_audit_data.py` | `scripts/validate_audit_data.py` |
| `shared/scripts/youtube_search.py` | `scripts/youtube_search.py` |

### Lines changed

Line numbers are those of the original file.

`SKILL.md`

- after line 18: the notice line was added
- line 32: file paths only
- line 92: file paths only
- line 104: file paths only
- line 110: file paths only
- lines 123-124: file paths only
- line 155: file paths only
- line 165: file paths only
- lines 173-174: file paths only
- line 184: file paths only
- line 196: file paths only
- lines 206-207: file paths only
- lines 218-219: file paths only
- line 231: file paths only
- line 239: file paths only
- line 252: file paths only
- line 261: file paths only
- line 273: file paths only
- line 281: file paths only
- line 314: file paths only
- lines 332-333: file paths only

`references/auth-setup.md`

- line 115: file paths only
- line 176: file paths only
- line 179: file paths only

`LICENSE-UPSTREAM` and this file were added. Every other file is an unchanged copy.

## What was removed

Nothing was removed.

## Needs

- Python 3.11 to 3.14. `shared/scripts/claude-seo setup` makes a private Python environment and downloads the packages in `shared/requirements.txt` and, for page rendering, Chromium. The notice in `SKILL.md` tells the assistant to ask first.
- Google's PageSpeed service receives the page address when speed is measured.
- Google steps use your own Google API key, service account or sign-in. If none is set, the script can fall back to an existing Google Cloud command line sign-in on the computer, as `auth-setup.md` of the seo-google skill explains.
- `indexing_notify.py` tells Google that a page was updated or deleted, without a question of its own. Have the assistant ask you first.
- Messages printed by the scripts may name install scripts of the author's repository that are not in this copy.
