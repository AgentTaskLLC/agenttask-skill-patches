# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/AgriciDaniel/claude-seo
- Source: https://github.com/AgriciDaniel/claude-seo/tree/b209a0976b2bf5b1363c537c2505a53c2680316f/skills/seo-ecommerce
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
| `shared/scripts/browser_proxy.py` | `scripts/browser_proxy.py` |
| `shared/scripts/claude-seo` | `scripts/claude-seo` |
| `shared/scripts/dataforseo_costs.py` | `scripts/dataforseo_costs.py` |
| `shared/scripts/dataforseo_merchant.py` | `scripts/dataforseo_merchant.py` |
| `shared/scripts/dataforseo_normalize.py` | `scripts/dataforseo_normalize.py` |
| `shared/scripts/parse_html.py` | `scripts/parse_html.py` |
| `shared/scripts/render_page.py` | `scripts/render_page.py` |
| `shared/scripts/runtime.py` | `scripts/runtime.py` |
| `shared/scripts/ucp_check.py` | `scripts/ucp_check.py` |
| `shared/scripts/url_safety.py` | `scripts/url_safety.py` |
| `shared/skills/seo-dataforseo/references/cost-tiers.md` | `skills/seo-dataforseo/references/cost-tiers.md` |

### Lines changed

Line numbers are those of the original file.

`SKILL.md`

- after line 16: the notice line was added
- lines 42-43: file paths only
- line 107: file paths only
- line 116: file paths only
- line 123: file paths only
- line 126: file paths only
- line 129: file paths only
- line 163: file paths only
- line 172: file paths only
- line 175: file paths only
- line 200: file paths only
- line 330: file paths only
- line 333: file paths only

`references/marketplace-endpoints.md`

- line 114: file paths only
- line 118: file paths only

`shared/skills/seo-dataforseo/references/cost-tiers.md`

- line 35: file paths only
- line 48: file paths only
- line 52:

  ````text
  - 5. After the call completes: on Claude Code plugin installs the `PostToolUse` hook (`hooks/pretool-guard.py`) logs the estimated spend automatically, so do NOT log it again or spend is double-counted. Only on manual installs or harnesses without `hooks/hooks.json`, log it yourself: `"${CLAUDE_PLUGIN_ROOT}/scripts/claude-seo" run dataforseo_costs.py log <endpoint> <cost>`
  + 5. After the call completes: log the estimated spend yourself: `"shared/scripts/claude-seo" run dataforseo_costs.py log <endpoint> <cost>`
  ````


`LICENSE-UPSTREAM` and this file were added. Every other file is an unchanged copy.

## What was removed

Nothing was removed.

## Needs

- Python 3.11 to 3.14. `shared/scripts/claude-seo setup` makes a private Python environment and downloads the packages in `shared/requirements.txt` and, for page rendering, Chromium. The notice in `SKILL.md` tells the assistant to ask first.
- The scripts open the web pages you name.
- DataForSEO steps are optional and need a paid account.
- Messages printed by the scripts may name install scripts of the author's repository that are not in this copy.
