# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/AgriciDaniel/claude-seo
- Source: https://github.com/AgriciDaniel/claude-seo/tree/b209a0976b2bf5b1363c537c2505a53c2680316f/extensions/matomo/skills/seo-matomo
- Licence: MIT (full text in LICENSE-UPSTREAM, copied from `LICENSE`)
- Date: 2026-12-31

The author does not endorse AgentTask or this copy. Nobody at AgentTask has run this skill or its scripts.

## What changed

- A one-line notice that AgentTask modified the file was added below the front matter of `SKILL.md`.
- Files the skill needs from elsewhere in the author's repository were added under `shared/`, in the same layout.
- File paths in the text were rewritten to those places. `${CLAUDE_PLUGIN_ROOT}/scripts/claude-seo` is now `shared/scripts/claude-seo`, `${CLAUDE_PLUGIN_ROOT}/skills/<name>/` and `../<name>/` are now `shared/skills/<name>/` (or this skill's own folder), and `schema/` and `extensions/<name>/docs/` are under `shared/`. Paths that start with `references/` inside a file of `shared/skills/<name>/` belong to that folder.
- Sentences that told the user to run the author's install scripts, which are not in this copy, were replaced with the manual step or a note.

### Files added (11)

Copied from the same repository and commit unless the line says otherwise. A file listed under "Lines changed" was edited after copying.

| File in this copy | Original path |
|---|---|
| `shared/agents/seo-matomo.md` | `extensions/matomo/agents/seo-matomo.md` |
| `shared/extensions/matomo/docs/MATOMO-SETUP.md` | `extensions/matomo/docs/MATOMO-SETUP.md` |
| `shared/pyproject.toml` | `pyproject.toml` |
| `shared/requirements.txt` | `requirements.txt` |
| `shared/scripts/claude-seo` | `scripts/claude-seo` |
| `shared/scripts/google_auth.py` | `scripts/google_auth.py` |
| `shared/scripts/matomo_auth.py` | `scripts/matomo_auth.py` |
| `shared/scripts/matomo_report.py` | `scripts/matomo_report.py` |
| `shared/scripts/profile_paths.py` | `scripts/profile_paths.py` |
| `shared/scripts/runtime.py` | `scripts/runtime.py` |
| `shared/scripts/url_safety.py` | `scripts/url_safety.py` |

### Lines changed

Line numbers are those of the original file.

`SKILL.md`

- line 6:

  ````text
  - compatibility: "Requires a Matomo instance URL and API token in matomo.json (0600) in the profile directory (CLAUDE_SEO_PROFILE_DIR, default ~/.config/claude-seo/), or MATOMO_URL / MATOMO_API_TOKEN / MATOMO_SITE_ID in the environment. Run extensions/matomo/install.sh to configure."
  + compatibility: "Requires a Matomo instance URL and API token in matomo.json (0600) in the profile directory (CLAUDE_SEO_PROFILE_DIR, default ~/.config/claude-seo/), or MATOMO_URL / MATOMO_API_TOKEN / MATOMO_SITE_ID in the environment. Run matomo_auth.py --setup to see how to configure it."
  ````

- after line 7: the notice line was added
- line 18:

  ````text
  - - Run `extensions/matomo/install.sh` or `install.ps1`.
  + - Run `"shared/scripts/claude-seo" run matomo_auth.py --setup` and follow the steps it prints.
  ````

- lines 27-33: file paths only
- line 58: file paths only
- line 80:

  ````text
  - `extensions/matomo/docs/MATOMO-SETUP.md` and SECURITY.md.
  + `shared/extensions/matomo/docs/MATOMO-SETUP.md` and [SECURITY.md](https://github.com/AgriciDaniel/claude-seo/blob/b209a0976b2bf5b1363c537c2505a53c2680316f/SECURITY.md).
  ````

- lines 92-93:

  ````text
  -   remind the user to run `extensions/matomo/install.sh` or
  -   `"${CLAUDE_PLUGIN_ROOT}/scripts/claude-seo" run matomo_auth.py --setup`.
  +   show the user the steps printed by
  +   `"shared/scripts/claude-seo" run matomo_auth.py --setup`.
  ````


`shared/agents/seo-matomo.md`

- lines 11-12: file paths only
- line 21:

  ````text
  - - Do not invent data; instruct the user to run `extensions/matomo/install.sh`
  + - Do not invent data; show the user the steps printed by `"shared/scripts/claude-seo" run matomo_auth.py --setup`
  ````

- lines 30-35: file paths only
- line 84:

  ````text
  -   unset and remind the user to run `extensions/matomo/install.sh`
  +   unset and show the user the steps printed by `"shared/scripts/claude-seo" run matomo_auth.py --setup`
  ````


`shared/extensions/matomo/docs/MATOMO-SETUP.md`

- lines 7-8: file paths only
- line 14:

  ````text
  - ## Install
  + ## Configure
  + 
  + The author's install and uninstall scripts are not in this copy. This command prints the steps:
  ````

- lines 17-18:

  ````text
  - ./extensions/matomo/install.sh
  - .\extensions\matomo\install.ps1
  + "shared/scripts/claude-seo" run matomo_auth.py --setup
  ````

- line 21:

  ````text
  - You'll be prompted for:
  + You need:
  ````

- lines 29-33:

  ````text
  - The installer writes them to `~/.config/claude-seo/matomo.json` with `0600`
  - permissions, atomically (temp file plus rename, so a crash never leaves a
  - half-written or truncated credential file). This is the same location and the
  - same guarded write pattern the `backlinks_auth` module uses for the Moz and
  - Bing keys. The token is deliberately kept out of `~/.claude/settings.json`,
  + Save them yourself as `matomo_url`, `matomo_token` and `matomo_site_id` in
  + `~/.config/claude-seo/matomo.json` with `0600` permissions. The token is deliberately kept out of `~/.claude/settings.json`,
  ````

- lines 36-37:

  ````text
  - For a per-project profile, run the installer with `CLAUDE_SEO_PROFILE_DIR`
  - set to the directory that project uses. It then writes `matomo.json` there
  + For a per-project profile, set `CLAUDE_SEO_PROFILE_DIR`
  + to the directory that project uses and put `matomo.json` there
  ````

- line 41:

  ````text
  - CLAUDE_SEO_PROFILE_DIR=~/.config/claude-seo/profiles/project-xyz ./extensions/matomo/install.sh
  + export CLAUDE_SEO_PROFILE_DIR=~/.config/claude-seo/profiles/project-xyz
  + "shared/scripts/claude-seo" run matomo_auth.py --check
  ````

- lines 94-97:

  ````text
  - `extensions/matomo/install.sh` and `install.ps1` detect a private instance
  - address at install time and print the exact line to add.
  - 
  - Full semantics: [SECURITY.md](../../../SECURITY.md).
  + Full semantics: [SECURITY.md](https://github.com/AgriciDaniel/claude-seo/blob/b209a0976b2bf5b1363c537c2505a53c2680316f/SECURITY.md).
  ````

- lines 106-108: file paths only
- lines 127-133:

  ````text
  - ```bash
  - ./extensions/matomo/uninstall.sh
  - ```
  - 
  - This removes the skill, the agent, and
  - `~/.config/claude-seo/matomo.json`, and clears any `MATOMO_*` entries a
  - pre-v2.4.0 installer had left in `~/.claude/settings.json`.
  + Remove this skill's folder and, if you no longer need it,
  + `~/.config/claude-seo/matomo.json`.
  ````


`LICENSE-UPSTREAM` and this file were added. Every other file is an unchanged copy.

## What was removed

Nothing was removed.

## Needs

- Python 3.11 to 3.14. `shared/scripts/claude-seo setup` makes a private Python environment and downloads the packages in `shared/requirements.txt` and, for page rendering, Chromium. The notice in `SKILL.md` tells the assistant to ask first.
- Google steps use your own Google API key, service account or sign-in. If none is set, the script can fall back to an existing Google Cloud command line sign-in on the computer, as `auth-setup.md` of the seo-google skill explains.
- Matomo steps need your own Matomo site and access token.
- Messages printed by the scripts may name install scripts of the author's repository that are not in this copy.
