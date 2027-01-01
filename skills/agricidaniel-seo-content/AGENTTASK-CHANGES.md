# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/AgriciDaniel/claude-seo
- Source: https://github.com/AgriciDaniel/claude-seo/tree/b209a0976b2bf5b1363c537c2505a53c2680316f/skills/seo-content
- Licence: MIT (full text in LICENSE-UPSTREAM, copied from `LICENSE`)
- Date: 2026-12-31

The author does not endorse AgentTask or this copy. Nobody at AgentTask has run this skill or its scripts.

## What changed

- A one-line notice that AgentTask modified the file was added below the front matter of `SKILL.md`.
- Files the skill needs from elsewhere in the author's repository were added under `shared/`, in the same layout.
- File paths in the text were rewritten to those places. `${CLAUDE_PLUGIN_ROOT}/scripts/claude-seo` is now `shared/scripts/claude-seo`, `${CLAUDE_PLUGIN_ROOT}/skills/<name>/` and `../<name>/` are now `shared/skills/<name>/` (or this skill's own folder), and `schema/` and `extensions/<name>/docs/` are under `shared/`. Paths that start with `references/` inside a file of `shared/skills/<name>/` belong to that folder.
- The `--local` option of `lighthouse_agentic.py` is turned off, because it downloads and runs an npm package each time. The text that used it now reads a report the user saved.

### Files added (29)

Copied from the same repository and commit unless the line says otherwise. A file listed under "Lines changed" was edited after copying.

| File in this copy | Original path |
|---|---|
| `shared/data/google-updates.json` | `data/google-updates.json` |
| `shared/pyproject.toml` | `pyproject.toml` |
| `shared/requirements.txt` | `requirements.txt` |
| `shared/scripts/agent_ux_check.py` | `scripts/agent_ux_check.py` |
| `shared/scripts/agentic_check.py` | `scripts/agentic_check.py` |
| `shared/scripts/agentic_fix.py` | `scripts/agentic_fix.py` |
| `shared/scripts/browser_proxy.py` | `scripts/browser_proxy.py` |
| `shared/scripts/claude-seo` | `scripts/claude-seo` |
| `shared/scripts/content_humanize.py` | `scripts/content_humanize.py` |
| `shared/scripts/google_auth.py` | `scripts/google_auth.py` |
| `shared/scripts/iptc_ai_label.py` | `scripts/iptc_ai_label.py` |
| `shared/scripts/lighthouse_agentic.py` | `scripts/lighthouse_agentic.py` |
| `shared/scripts/parse_html.py` | `scripts/parse_html.py` |
| `shared/scripts/profile_paths.py` | `scripts/profile_paths.py` |
| `shared/scripts/render_page.py` | `scripts/render_page.py` |
| `shared/scripts/runtime.py` | `scripts/runtime.py` |
| `shared/scripts/seo_updates.py` | `scripts/seo_updates.py` |
| `shared/scripts/ucp_check.py` | `scripts/ucp_check.py` |
| `shared/scripts/url_safety.py` | `scripts/url_safety.py` |
| `shared/skills/seo-agentic/references/agent-friendly-pages.md` | `skills/seo-agentic/references/agent-friendly-pages.md` |
| `shared/skills/seo-agentic/references/lighthouse-agentic-category.md` | `skills/seo-agentic/references/lighthouse-agentic-category.md` |
| `shared/skills/seo-agentic/references/vendor-matrix.md` | `skills/seo-agentic/references/vendor-matrix.md` |
| `shared/skills/seo-agentic/references/webmcp.md` | `skills/seo-agentic/references/webmcp.md` |
| `shared/skills/seo-ecommerce/references/ucp-universal-commerce-protocol.md` | `skills/seo-ecommerce/references/ucp-universal-commerce-protocol.md` |
| `shared/skills/seo-geo/references/google-ai-optimization-guide.md` | `skills/seo-geo/references/google-ai-optimization-guide.md` |
| `shared/skills/seo-images/LICENSE.txt` | `skills/seo-images/LICENSE.txt` |
| `shared/skills/seo-images/SKILL.md` | `skills/seo-images/SKILL.md` |
| `shared/skills/seo/references/eeat-framework.md` | `skills/seo/references/eeat-framework.md` |
| `shared/skills/seo/references/eeat-scoring-guide.md` | `skills/seo/references/eeat-scoring-guide.md` |

### Lines changed

Line numbers are those of the original file.

`SKILL.md`

- after line 15: the notice line was added
- line 39: file paths only
- lines 146-147: file paths only
- line 168: file paths only
- line 200: file paths only
- line 214: file paths only

`shared/scripts/lighthouse_agentic.py`

- line 594:

  ````text
  +     if args.local:
  +         parser.error("--local is turned off in AgentTask's copy: it downloads and runs an npm package. Run Lighthouse yourself and pass the saved report with --from-json.")
  ````


`shared/skills/seo-agentic/references/agent-friendly-pages.md`

- line 99: file paths only
- line 102: file paths only
- line 105: file paths only

`shared/skills/seo-agentic/references/lighthouse-agentic-category.md`

- line 15:

  ````text
  - | Lighthouse CLI | `"${CLAUDE_PLUGIN_ROOT}/scripts/claude-seo" run lighthouse_agentic.py <url> --local` (pins `lighthouse@13.5.0` and routes Chromium through `url_safety.py` and `browser_proxy.py`; Node 22.19+). |
  + | Lighthouse CLI | The user runs it and saves the report as JSON; read it with `"shared/scripts/claude-seo" run lighthouse_agentic.py --from-json report.json`. The script's `--local` option is turned off in AgentTask's copy. |
  ````


`shared/skills/seo-geo/references/google-ai-optimization-guide.md`

- line 108: file paths only
- line 118: file paths only
- line 122: file paths only
- line 128: file paths only
- line 149: file paths only

`shared/skills/seo-images/SKILL.md`

- line 67: file paths only
- line 129: file paths only
- line 346: file paths only
- line 349: file paths only
- line 352: file paths only

`LICENSE-UPSTREAM` and this file were added. Every other file is an unchanged copy.

## What was removed

Nothing was removed.

## Needs

- Python 3.11 to 3.14. `shared/scripts/claude-seo setup` makes a private Python environment and downloads the packages in `shared/requirements.txt` and, for page rendering, Chromium. The notice in `SKILL.md` tells the assistant to ask first.
- The scripts open the web pages you name.
- Google steps use your own Google API key, service account or sign-in. If none is set, the script can fall back to an existing Google Cloud command line sign-in on the computer, as `auth-setup.md` of the seo-google skill explains.
- Messages printed by the scripts may name install scripts of the author's repository that are not in this copy.
