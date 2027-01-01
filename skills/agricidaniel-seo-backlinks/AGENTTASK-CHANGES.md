# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/AgriciDaniel/claude-seo
- Source: https://github.com/AgriciDaniel/claude-seo/tree/b209a0976b2bf5b1363c537c2505a53c2680316f/skills/seo-backlinks
- Licence: MIT (full text in LICENSE-UPSTREAM, copied from `LICENSE`)
- Date: 2026-12-31

The author does not endorse AgentTask or this copy. Nobody at AgentTask has run this skill or its scripts.

## What changed

- A one-line notice that AgentTask modified the file was added below the front matter of `SKILL.md`.
- Files the skill needs from elsewhere in the author's repository were added under `shared/`, in the same layout.
- File paths in the text were rewritten to those places. `${CLAUDE_PLUGIN_ROOT}/scripts/claude-seo` is now `shared/scripts/claude-seo`, `${CLAUDE_PLUGIN_ROOT}/skills/<name>/` and `../<name>/` are now `shared/skills/<name>/` (or this skill's own folder), and `schema/` and `extensions/<name>/docs/` are under `shared/`. Paths that start with `references/` inside a file of `shared/skills/<name>/` belong to that folder.
- Sentences that told the user to run the author's install scripts, which are not in this copy, were replaced with the manual step or a note.

### Files added (20)

Copied from the same repository and commit unless the line says otherwise. A file listed under "Lines changed" was edited after copying.

| File in this copy | Original path |
|---|---|
| `shared/pyproject.toml` | `pyproject.toml` |
| `shared/requirements.txt` | `requirements.txt` |
| `shared/scripts/backlinks_auth.py` | `scripts/backlinks_auth.py` |
| `shared/scripts/bing_webmaster.py` | `scripts/bing_webmaster.py` |
| `shared/scripts/browser_proxy.py` | `scripts/browser_proxy.py` |
| `shared/scripts/claude-seo` | `scripts/claude-seo` |
| `shared/scripts/commoncrawl_graph.py` | `scripts/commoncrawl_graph.py` |
| `shared/scripts/fetch_page.py` | `scripts/fetch_page.py` |
| `shared/scripts/google_auth.py` | `scripts/google_auth.py` |
| `shared/scripts/keywordseverywhere_api.py` | `scripts/keywordseverywhere_api.py` |
| `shared/scripts/moz_api.py` | `scripts/moz_api.py` |
| `shared/scripts/parse_html.py` | `scripts/parse_html.py` |
| `shared/scripts/profile_paths.py` | `scripts/profile_paths.py` |
| `shared/scripts/render_page.py` | `scripts/render_page.py` |
| `shared/scripts/runtime.py` | `scripts/runtime.py` |
| `shared/scripts/url_safety.py` | `scripts/url_safety.py` |
| `shared/scripts/validate_backlink_report.py` | `scripts/validate_backlink_report.py` |
| `shared/scripts/verify_backlinks.py` | `scripts/verify_backlinks.py` |
| `shared/skills/seo/references/backlink-quality.md` | `skills/seo/references/backlink-quality.md` |
| `shared/skills/seo/references/free-backlink-sources.md` | `skills/seo/references/free-backlink-sources.md` |

### Lines changed

Line numbers are those of the original file.

`SKILL.md`

- after line 13: the notice line was added
- lines 21-23: file paths only
- line 27: file paths only
- line 52: file paths only
- line 54: file paths only
- line 56: file paths only
- line 71: file paths only
- line 73: file paths only
- line 92: file paths only
- line 94: file paths only
- line 106: file paths only
- line 108: file paths only
- line 124: file paths only
- line 130: file paths only
- line 142: file paths only
- line 146: file paths only
- line 158: file paths only
- line 225: file paths only
- line 267:

  ````text
  - | DataForSEO unavailable | Extension not installed | Run `./extensions/dataforseo/install.sh` |
  + | DataForSEO unavailable | Extension not installed | Paid and optional; the extension is in the author's repository, not in this copy |
  ````

- lines 318-319: file paths only

`shared/skills/seo/references/free-backlink-sources.md`

- line 44: file paths only
- line 56: file paths only
- line 69: file paths only
- line 80: file paths only
- line 88: file paths only

`LICENSE-UPSTREAM` and this file were added. Every other file is an unchanged copy.

## What was removed

Nothing was removed.

## Needs

- Python 3.11 to 3.14. `shared/scripts/claude-seo setup` makes a private Python environment and downloads the packages in `shared/requirements.txt` and, for page rendering, Chromium. The notice in `SKILL.md` tells the assistant to ask first.
- The scripts open the web pages you name.
- Google steps use your own Google API key, service account or sign-in. If none is set, the script can fall back to an existing Google Cloud command line sign-in on the computer, as `auth-setup.md` of the seo-google skill explains.
- Moz, Bing and Keywords Everywhere keys are optional.
- Messages printed by the scripts may name install scripts of the author's repository that are not in this copy.
