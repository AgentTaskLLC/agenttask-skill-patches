# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/AgriciDaniel/claude-seo
- Source: https://github.com/AgriciDaniel/claude-seo/tree/b209a0976b2bf5b1363c537c2505a53c2680316f/skills/seo-technical
- Licence: MIT (full text in LICENSE-UPSTREAM, copied from `LICENSE`)
- Date: 2026-12-31

The author does not endorse AgentTask or this copy. Nobody at AgentTask has run this skill or its scripts.

## What changed

- A one-line notice that AgentTask modified the file was added below the front matter of `SKILL.md`.
- Files the skill needs from elsewhere in the author's repository were added under `shared/`, in the same layout.
- File paths in the text were rewritten to those places. `${CLAUDE_PLUGIN_ROOT}/scripts/claude-seo` is now `shared/scripts/claude-seo`, `${CLAUDE_PLUGIN_ROOT}/skills/<name>/` and `../<name>/` are now `shared/skills/<name>/` (or this skill's own folder), and `schema/` and `extensions/<name>/docs/` are under `shared/`. Paths that start with `references/` inside a file of `shared/skills/<name>/` belong to that folder.

### Files added (24)

Copied from the same repository and commit unless the line says otherwise. A file listed under "Lines changed" was edited after copying.

| File in this copy | Original path |
|---|---|
| `shared/pyproject.toml` | `pyproject.toml` |
| `shared/requirements.txt` | `requirements.txt` |
| `shared/scripts/agent_ux_check.py` | `scripts/agent_ux_check.py` |
| `shared/scripts/agentic_check.py` | `scripts/agentic_check.py` |
| `shared/scripts/browser_proxy.py` | `scripts/browser_proxy.py` |
| `shared/scripts/claude-seo` | `scripts/claude-seo` |
| `shared/scripts/crux_history.py` | `scripts/crux_history.py` |
| `shared/scripts/fetch_page.py` | `scripts/fetch_page.py` |
| `shared/scripts/ga4_report.py` | `scripts/ga4_report.py` |
| `shared/scripts/google_auth.py` | `scripts/google_auth.py` |
| `shared/scripts/google_properties.py` | `scripts/google_properties.py` |
| `shared/scripts/gsc_inspect.py` | `scripts/gsc_inspect.py` |
| `shared/scripts/gsc_query.py` | `scripts/gsc_query.py` |
| `shared/scripts/indexing_notify.py` | `scripts/indexing_notify.py` |
| `shared/scripts/page_checks.py` | `scripts/page_checks.py` |
| `shared/scripts/pagespeed_check.py` | `scripts/pagespeed_check.py` |
| `shared/scripts/parse_html.py` | `scripts/parse_html.py` |
| `shared/scripts/profile_paths.py` | `scripts/profile_paths.py` |
| `shared/scripts/render_page.py` | `scripts/render_page.py` |
| `shared/scripts/runtime.py` | `scripts/runtime.py` |
| `shared/scripts/sitemap_discovery.py` | `scripts/sitemap_discovery.py` |
| `shared/scripts/transport_check.py` | `scripts/transport_check.py` |
| `shared/scripts/url_safety.py` | `scripts/url_safety.py` |
| `shared/skills/seo-google/references/auth-setup.md` | `skills/seo-google/references/auth-setup.md` |

### Lines changed

Line numbers are those of the original file.

`SKILL.md`

- after line 16: the notice line was added
- line 23: file paths only
- line 107: file paths only
- line 166: file paths only
- line 215: file paths only
- line 256: file paths only
- line 266: file paths only
- line 280:

  ````text
  - `host:port` matches that port only; a bare `host` matches any port. With the variable unset the policy is unchanged. Never suggest setting it for a host the user does not control. See SECURITY.md.
  + `host:port` matches that port only; a bare `host` matches any port. With the variable unset the policy is unchanged. Never suggest setting it for a host the user does not control. See [SECURITY.md](https://github.com/AgriciDaniel/claude-seo/blob/b209a0976b2bf5b1363c537c2505a53c2680316f/SECURITY.md).
  ````

- line 286:

  ````text
  - It trusts the proxy only. Audit targets, redirect hops and everything a rendered page requests must still be public, the proxy's own address included, and link-local and cloud metadata addresses stay refused even when listed. The browser accepts `http://` proxies only. Prefer `host:port`, never suggest it for a proxy the user does not control, and see SECURITY.md for what the proxy is then trusted with.
  + It trusts the proxy only. Audit targets, redirect hops and everything a rendered page requests must still be public, the proxy's own address included, and link-local and cloud metadata addresses stay refused even when listed. The browser accepts `http://` proxies only. Prefer `host:port`, never suggest it for a proxy the user does not control, and see [SECURITY.md](https://github.com/AgriciDaniel/claude-seo/blob/b209a0976b2bf5b1363c537c2505a53c2680316f/SECURITY.md) for what the proxy is then trusted with.
  ````


`references/stack-cve-exposure.md`

- line 56: file paths only
- line 95:

  ````text
  - - SECURITY.md and the `CLAUDE_SEO_LOCAL_TARGETS` allowlist for pre-deployment
  + - [SECURITY.md](https://github.com/AgriciDaniel/claude-seo/blob/b209a0976b2bf5b1363c537c2505a53c2680316f/SECURITY.md) and the `CLAUDE_SEO_LOCAL_TARGETS` allowlist for pre-deployment
  ````


`shared/skills/seo-google/references/auth-setup.md`

- line 115: file paths only
- line 176: file paths only
- line 179: file paths only

`LICENSE-UPSTREAM` and this file were added. Every other file is an unchanged copy.

## What was removed

Nothing was removed.

## Needs

- Python 3.11 to 3.14. `shared/scripts/claude-seo setup` makes a private Python environment and downloads the packages in `shared/requirements.txt` and, for page rendering, Chromium. The notice in `SKILL.md` tells the assistant to ask first.
- The scripts open the web pages you name.
- Google's PageSpeed service receives the page address when speed is measured.
- Google steps use your own Google API key, service account or sign-in. If none is set, the script can fall back to an existing Google Cloud command line sign-in on the computer, as `auth-setup.md` of the seo-google skill explains.
- `indexing_notify.py` tells Google that a page was updated or deleted, without a question of its own. Have the assistant ask you first.
- Messages printed by the scripts may name install scripts of the author's repository that are not in this copy.
