# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/AgriciDaniel/claude-seo
- Source: https://github.com/AgriciDaniel/claude-seo/tree/b209a0976b2bf5b1363c537c2505a53c2680316f/skills/seo-bing
- Licence: MIT (full text in LICENSE-UPSTREAM, copied from `LICENSE`)
- Date: 2026-12-31

The author does not endorse AgentTask or this copy. Nobody at AgentTask has run this skill or its scripts.

## What changed

- A one-line notice that AgentTask modified the file was added below the front matter of `SKILL.md`.
- Files the skill needs from elsewhere in the author's repository were added under `shared/`, in the same layout.
- File paths in the text were rewritten to those places. `${CLAUDE_PLUGIN_ROOT}/scripts/claude-seo` is now `shared/scripts/claude-seo`, `${CLAUDE_PLUGIN_ROOT}/skills/<name>/` and `../<name>/` are now `shared/skills/<name>/` (or this skill's own folder), and `schema/` and `extensions/<name>/docs/` are under `shared/`. Paths that start with `references/` inside a file of `shared/skills/<name>/` belong to that folder.
- Sentences that told the user to run the author's install scripts, which are not in this copy, were replaced with the manual step or a note.

### Files added (14)

Copied from the same repository and commit unless the line says otherwise. A file listed under "Lines changed" was edited after copying.

| File in this copy | Original path |
|---|---|
| `shared/pyproject.toml` | `pyproject.toml` |
| `shared/requirements.txt` | `requirements.txt` |
| `shared/scripts/backlinks_auth.py` | `scripts/backlinks_auth.py` |
| `shared/scripts/bing_webmaster.py` | `scripts/bing_webmaster.py` |
| `shared/scripts/browser_proxy.py` | `scripts/browser_proxy.py` |
| `shared/scripts/claude-seo` | `scripts/claude-seo` |
| `shared/scripts/fetch_page.py` | `scripts/fetch_page.py` |
| `shared/scripts/google_auth.py` | `scripts/google_auth.py` |
| `shared/scripts/indexnow_submit.py` | `scripts/indexnow_submit.py` |
| `shared/scripts/parse_html.py` | `scripts/parse_html.py` |
| `shared/scripts/profile_paths.py` | `scripts/profile_paths.py` |
| `shared/scripts/render_page.py` | `scripts/render_page.py` |
| `shared/scripts/runtime.py` | `scripts/runtime.py` |
| `shared/scripts/url_safety.py` | `scripts/url_safety.py` |

### Lines changed

Line numbers are those of the original file.

`SKILL.md`

- line 9:

  ````text
  - compatibility: "Requires BING_WEBMASTER_API_KEY and (optionally) INDEXNOW_KEY in ~/.config/claude-seo/bing-webmaster.json (or $CLAUDE_SEO_PROFILE_DIR/bing-webmaster.json; env vars override). The skill ships with the claude-seo plugin; run extensions/bing-webmaster/install.sh once to store the keys."
  + compatibility: "Requires BING_WEBMASTER_API_KEY and (optionally) INDEXNOW_KEY in ~/.config/claude-seo/bing-webmaster.json (or $CLAUDE_SEO_PROFILE_DIR/bing-webmaster.json; env vars override). Write the keys into that file once, readable by you only."
  ````

- after line 10: the notice line was added
- lines 21-26:

  ````text
  - - This skill loads with the claude-seo plugin, so a plugin install needs no
  -   skill copy. Manual installs get it from the main installer.
  - - Store the keys once: run `extensions/bing-webmaster/install.sh` or `install.ps1`
  -   from the plugin or repository folder. It writes `BING_WEBMASTER_API_KEY`,
  -   `INDEXNOW_KEY`, and `INDEXNOW_KEY_LOCATION` to
  -   `~/.config/claude-seo/bing-webmaster.json` (respecting `CLAUDE_SEO_PROFILE_DIR`,
  + - Store the keys once, as the JSON fields `BING_WEBMASTER_API_KEY`,
  +   `INDEXNOW_KEY`, and `INDEXNOW_KEY_LOCATION` in
  +   `~/.config/claude-seo/bing-webmaster.json`, readable by you only (respecting `CLAUDE_SEO_PROFILE_DIR`,
  ````

- lines 36-40: file paths only

`LICENSE-UPSTREAM` and this file were added. Every other file is an unchanged copy.

## What was removed

Nothing was removed.

## Needs

- Python 3.11 to 3.14. `shared/scripts/claude-seo setup` makes a private Python environment and downloads the packages in `shared/requirements.txt` and, for page rendering, Chromium. The notice in `SKILL.md` tells the assistant to ask first.
- The scripts open the web pages you name.
- Google steps use your own Google API key, service account or sign-in. If none is set, the script can fall back to an existing Google Cloud command line sign-in on the computer, as `auth-setup.md` of the seo-google skill explains.
- `indexnow_submit.py` sends page addresses to api.indexnow.org.
- Moz, Bing and Keywords Everywhere keys are optional.
- Messages printed by the scripts may name install scripts of the author's repository that are not in this copy.
