# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/AgriciDaniel/claude-seo
- Source: https://github.com/AgriciDaniel/claude-seo/tree/b209a0976b2bf5b1363c537c2505a53c2680316f/skills/seo-shopify
- Licence: MIT (full text in LICENSE-UPSTREAM, copied from `LICENSE`)
- Date: 2026-12-31

The author does not endorse AgentTask or this copy. Nobody at AgentTask has run this skill or its scripts.

## What changed

- A one-line notice that AgentTask modified the file was added below the front matter of `SKILL.md`.
- Files the skill needs from elsewhere in the author's repository were added under `shared/`, in the same layout.
- File paths in the text were rewritten to those places. `${CLAUDE_PLUGIN_ROOT}/scripts/claude-seo` is now `shared/scripts/claude-seo`, `${CLAUDE_PLUGIN_ROOT}/skills/<name>/` and `../<name>/` are now `shared/skills/<name>/` (or this skill's own folder), and `schema/` and `extensions/<name>/docs/` are under `shared/`. Paths that start with `references/` inside a file of `shared/skills/<name>/` belong to that folder.
- The `--local` option of `lighthouse_agentic.py` is turned off, because it downloads and runs an npm package each time. The text that used it now reads a report the user saved.
- Sentences that told the user to run the author's install scripts, which are not in this copy, were replaced with the manual step or a note.

### Files added (117)

Copied from the same repository and commit unless the line says otherwise. A file listed under "Lines changed" was edited after copying.

| File in this copy | Original path |
|---|---|
| `shared/agents/seo-agentic.md` | `agents/seo-agentic.md` |
| `shared/agents/seo-backlinks.md` | `agents/seo-backlinks.md` |
| `shared/agents/seo-cluster.md` | `agents/seo-cluster.md` |
| `shared/agents/seo-content.md` | `agents/seo-content.md` |
| `shared/agents/seo-drift.md` | `agents/seo-drift.md` |
| `shared/agents/seo-ecommerce.md` | `agents/seo-ecommerce.md` |
| `shared/agents/seo-geo.md` | `agents/seo-geo.md` |
| `shared/agents/seo-google.md` | `agents/seo-google.md` |
| `shared/agents/seo-local.md` | `agents/seo-local.md` |
| `shared/agents/seo-maps.md` | `agents/seo-maps.md` |
| `shared/agents/seo-matomo.md` | `extensions/matomo/agents/seo-matomo.md` |
| `shared/agents/seo-performance.md` | `agents/seo-performance.md` |
| `shared/agents/seo-posthog.md` | `agents/seo-posthog.md` |
| `shared/agents/seo-schema.md` | `agents/seo-schema.md` |
| `shared/agents/seo-sitemap.md` | `agents/seo-sitemap.md` |
| `shared/agents/seo-sxo.md` | `agents/seo-sxo.md` |
| `shared/agents/seo-technical.md` | `agents/seo-technical.md` |
| `shared/agents/seo-visual.md` | `agents/seo-visual.md` |
| `shared/data/google-updates.json` | `data/google-updates.json` |
| `shared/extensions/posthog/docs/POSTHOG-SETUP.md` | `extensions/posthog/docs/POSTHOG-SETUP.md` |
| `shared/extensions/shopify/.shopify-env.example` | `extensions/shopify/.shopify-env.example` |
| `shared/extensions/shopify/docs/SHOPIFY-SETUP.md` | `extensions/shopify/docs/SHOPIFY-SETUP.md` |
| `shared/pyproject.toml` | `pyproject.toml` |
| `shared/requirements.txt` | `requirements.txt` |
| `shared/schema/templates.json` | `schema/templates.json` |
| `shared/scripts/agent_ux_check.py` | `scripts/agent_ux_check.py` |
| `shared/scripts/agentic_check.py` | `scripts/agentic_check.py` |
| `shared/scripts/agentic_fix.py` | `scripts/agentic_fix.py` |
| `shared/scripts/backlinks_auth.py` | `scripts/backlinks_auth.py` |
| `shared/scripts/bing_webmaster.py` | `scripts/bing_webmaster.py` |
| `shared/scripts/browser_proxy.py` | `scripts/browser_proxy.py` |
| `shared/scripts/capture_screenshot.py` | `scripts/capture_screenshot.py` |
| `shared/scripts/claude-seo` | `scripts/claude-seo` |
| `shared/scripts/commoncrawl_graph.py` | `scripts/commoncrawl_graph.py` |
| `shared/scripts/content_quality.py` | `scripts/content_quality.py` |
| `shared/scripts/crawl_site.py` | `scripts/crawl_site.py` |
| `shared/scripts/crux_history.py` | `scripts/crux_history.py` |
| `shared/scripts/dataforseo_costs.py` | `scripts/dataforseo_costs.py` |
| `shared/scripts/dataforseo_merchant.py` | `scripts/dataforseo_merchant.py` |
| `shared/scripts/dataforseo_normalize.py` | `scripts/dataforseo_normalize.py` |
| `shared/scripts/drift_baseline.py` | `scripts/drift_baseline.py` |
| `shared/scripts/drift_compare.py` | `scripts/drift_compare.py` |
| `shared/scripts/drift_history.py` | `scripts/drift_history.py` |
| `shared/scripts/drift_report.py` | `scripts/drift_report.py` |
| `shared/scripts/fetch_page.py` | `scripts/fetch_page.py` |
| `shared/scripts/ga4_report.py` | `scripts/ga4_report.py` |
| `shared/scripts/google_auth.py` | `scripts/google_auth.py` |
| `shared/scripts/google_properties.py` | `scripts/google_properties.py` |
| `shared/scripts/google_report.py` | `scripts/google_report.py` |
| `shared/scripts/gsc_inspect.py` | `scripts/gsc_inspect.py` |
| `shared/scripts/gsc_query.py` | `scripts/gsc_query.py` |
| `shared/scripts/indexing_notify.py` | `scripts/indexing_notify.py` |
| `shared/scripts/iptc_ai_label.py` | `scripts/iptc_ai_label.py` |
| `shared/scripts/keyword_discover.py` | `scripts/keyword_discover.py` |
| `shared/scripts/lighthouse_agentic.py` | `scripts/lighthouse_agentic.py` |
| `shared/scripts/matomo_auth.py` | `scripts/matomo_auth.py` |
| `shared/scripts/matomo_report.py` | `scripts/matomo_report.py` |
| `shared/scripts/metadata_template.py` | `scripts/metadata_template.py` |
| `shared/scripts/moz_api.py` | `scripts/moz_api.py` |
| `shared/scripts/page_checks.py` | `scripts/page_checks.py` |
| `shared/scripts/pagespeed_check.py` | `scripts/pagespeed_check.py` |
| `shared/scripts/parse_html.py` | `scripts/parse_html.py` |
| `shared/scripts/profile_paths.py` | `scripts/profile_paths.py` |
| `shared/scripts/render_page.py` | `scripts/render_page.py` |
| `shared/scripts/runtime.py` | `scripts/runtime.py` |
| `shared/scripts/schema_generate.py` | `scripts/schema_generate.py` |
| `shared/scripts/seo_updates.py` | `scripts/seo_updates.py` |
| `shared/scripts/shopify_crawl.py` | `scripts/shopify_crawl.py` |
| `shared/scripts/shopify_env.py` | `scripts/shopify_env.py` |
| `shared/scripts/sitemap_discovery.py` | `scripts/sitemap_discovery.py` |
| `shared/scripts/transport_check.py` | `scripts/transport_check.py` |
| `shared/scripts/ucp_check.py` | `scripts/ucp_check.py` |
| `shared/scripts/url_safety.py` | `scripts/url_safety.py` |
| `shared/scripts/validate_audit_data.py` | `scripts/validate_audit_data.py` |
| `shared/scripts/validate_backlink_report.py` | `scripts/validate_backlink_report.py` |
| `shared/scripts/verify_backlinks.py` | `scripts/verify_backlinks.py` |
| `shared/skills/seo-agentic/references/agent-friendly-pages.md` | `skills/seo-agentic/references/agent-friendly-pages.md` |
| `shared/skills/seo-agentic/references/lighthouse-agentic-category.md` | `skills/seo-agentic/references/lighthouse-agentic-category.md` |
| `shared/skills/seo-agentic/references/vendor-matrix.md` | `skills/seo-agentic/references/vendor-matrix.md` |
| `shared/skills/seo-agentic/references/webmcp.md` | `skills/seo-agentic/references/webmcp.md` |
| `shared/skills/seo-audit/LICENSE.txt` | `skills/seo-audit/LICENSE.txt` |
| `shared/skills/seo-audit/SKILL.md` | `skills/seo-audit/SKILL.md` |
| `shared/skills/seo-audit/references/audit-deliverables.md` | `skills/seo-audit/references/audit-deliverables.md` |
| `shared/skills/seo-cluster/references/execution-workflow.md` | `skills/seo-cluster/references/execution-workflow.md` |
| `shared/skills/seo-cluster/references/hub-spoke-architecture.md` | `skills/seo-cluster/references/hub-spoke-architecture.md` |
| `shared/skills/seo-cluster/references/serp-overlap-methodology.md` | `skills/seo-cluster/references/serp-overlap-methodology.md` |
| `shared/skills/seo-ecommerce/references/ucp-universal-commerce-protocol.md` | `skills/seo-ecommerce/references/ucp-universal-commerce-protocol.md` |
| `shared/skills/seo-geo/references/google-ai-optimization-guide.md` | `skills/seo-geo/references/google-ai-optimization-guide.md` |
| `shared/skills/seo-geo/references/live-visibility-and-entity.md` | `skills/seo-geo/references/live-visibility-and-entity.md` |
| `shared/skills/seo-geo/references/llmstxt-evidence.md` | `skills/seo-geo/references/llmstxt-evidence.md` |
| `shared/skills/seo-google/references/auth-setup.md` | `skills/seo-google/references/auth-setup.md` |
| `shared/skills/seo-images/LICENSE.txt` | `skills/seo-images/LICENSE.txt` |
| `shared/skills/seo-images/SKILL.md` | `skills/seo-images/SKILL.md` |
| `shared/skills/seo-schema/references/deprecated-types-2024-2026.md` | `skills/seo-schema/references/deprecated-types-2024-2026.md` |
| `shared/skills/seo-sxo/references/page-type-taxonomy.md` | `skills/seo-sxo/references/page-type-taxonomy.md` |
| `shared/skills/seo-sxo/references/persona-scoring.md` | `skills/seo-sxo/references/persona-scoring.md` |
| `shared/skills/seo-sxo/references/user-story-framework.md` | `skills/seo-sxo/references/user-story-framework.md` |
| `shared/skills/seo-sxo/references/wireframe-templates.md` | `skills/seo-sxo/references/wireframe-templates.md` |
| `shared/skills/seo/LICENSE.txt` | `skills/seo/LICENSE.txt` |
| `shared/skills/seo/SKILL.md` | `skills/seo/SKILL.md` |
| `shared/skills/seo/references/backlink-quality.md` | `skills/seo/references/backlink-quality.md` |
| `shared/skills/seo/references/cwv-thresholds.md` | `skills/seo/references/cwv-thresholds.md` |
| `shared/skills/seo/references/eeat-framework.md` | `skills/seo/references/eeat-framework.md` |
| `shared/skills/seo/references/eeat-scoring-guide.md` | `skills/seo/references/eeat-scoring-guide.md` |
| `shared/skills/seo/references/free-backlink-sources.md` | `skills/seo/references/free-backlink-sources.md` |
| `shared/skills/seo/references/local-schema-multilocation.md` | `skills/seo/references/local-schema-multilocation.md` |
| `shared/skills/seo/references/local-schema-types.md` | `skills/seo/references/local-schema-types.md` |
| `shared/skills/seo/references/local-search-behavior.md` | `skills/seo/references/local-search-behavior.md` |
| `shared/skills/seo/references/local-seo-signals.md` | `skills/seo/references/local-seo-signals.md` |
| `shared/skills/seo/references/maps-api-endpoints.md` | `skills/seo/references/maps-api-endpoints.md` |
| `shared/skills/seo/references/maps-free-apis.md` | `skills/seo/references/maps-free-apis.md` |
| `shared/skills/seo/references/maps-gbp-checklist.md` | `skills/seo/references/maps-gbp-checklist.md` |
| `shared/skills/seo/references/maps-geo-grid.md` | `skills/seo/references/maps-geo-grid.md` |
| `shared/skills/seo/references/quality-gates.md` | `skills/seo/references/quality-gates.md` |
| `shared/skills/seo/references/schema-types.md` | `skills/seo/references/schema-types.md` |
| `shared/skills/seo/references/thinking-framework-validate-act.md` | `skills/seo/references/thinking-framework-validate-act.md` |
| `shared/skills/seo/references/thinking-framework.md` | `skills/seo/references/thinking-framework.md` |

### Lines changed

Line numbers are those of the original file.

`SKILL.md`

- after line 8: the notice line was added
- line 47: file paths only
- line 70: file paths only
- line 154: file paths only

`shared/agents/seo-agentic.md`

- line 13: file paths only
- line 16: file paths only
- line 21: file paths only
- line 33: file paths only

`shared/agents/seo-backlinks.md`

- line 11: file paths only
- line 20: file paths only
- line 22: file paths only
- line 32: file paths only
- lines 34-36: file paths only
- line 42: file paths only
- line 44: file paths only
- lines 74-75: file paths only
- line 95: file paths only
- line 114:

  ````text
  - - If all free sources fail, suggest DataForSEO extension: `./extensions/dataforseo/install.sh`
  + - If all free sources fail, suggest the DataForSEO extension of the author's repository (not in this copy; paid)
  ````

- line 118: file paths only

`shared/agents/seo-cluster.md`

- line 29: file paths only
- line 88: file paths only
- lines 103-105: file paths only

`shared/agents/seo-content.md`

- lines 14-15: file paths only
- lines 27-28: file paths only
- line 46: file paths only
- line 53: file paths only
- line 112: file paths only

`shared/agents/seo-drift.md`

- lines 20-23: file paths only

`shared/agents/seo-ecommerce.md`

- line 21: file paths only
- line 24: file paths only
- line 30: file paths only
- line 39: file paths only
- line 68: file paths only

`shared/agents/seo-geo.md`

- line 13: file paths only
- line 99: file paths only

`shared/agents/seo-google.md`

- line 11: file paths only
- lines 19-20: file paths only
- line 25: file paths only
- lines 28-29: file paths only
- lines 34-35: file paths only
- line 62: file paths only
- line 74: file paths only

`shared/agents/seo-local.md`

- line 56: file paths only
- line 61: file paths only
- line 85: file paths only

`shared/agents/seo-maps.md`

- lines 61-67: file paths only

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


`shared/agents/seo-performance.md`

- line 28: file paths only
- line 64: file paths only
- line 70: file paths only
- line 76: file paths only
- line 79: file paths only
- lines 81-82:

  ````text
  - # Local Lighthouse (guarded bundled wrapper: pins lighthouse@13.5.0 and routes Chromium through url_safety.py + browser_proxy.py)
  - "${CLAUDE_PLUGIN_ROOT}/scripts/claude-seo" run lighthouse_agentic.py URL --local --categories performance,seo,accessibility,best-practices
  + # Lighthouse report the user ran and saved as JSON (--local is turned off in AgentTask's copy)
  + "shared/scripts/claude-seo" run lighthouse_agentic.py --from-json report.json --categories performance,seo,accessibility,best-practices
  ````

- lines 89-90: file paths only

`shared/agents/seo-posthog.md`

- line 42: file paths only

`shared/agents/seo-schema.md`

- line 37: file paths only
- line 64:

  ````text
  - For video schema types (VideoObject, BroadcastEvent, Clip, SeekToAction), see the schema templates file at `schema/templates.json` in the plugin root.
  + For video schema types (VideoObject, BroadcastEvent, Clip, SeekToAction), see the schema templates file at `shared/schema/templates.json`.
  ````

- line 76: file paths only

`shared/agents/seo-sitemap.md`

- line 13: file paths only

`shared/agents/seo-sxo.md`

- lines 23-24: file paths only
- line 32: file paths only
- line 47: file paths only
- line 61: file paths only
- line 68: file paths only
- line 91: file paths only
- line 102: file paths only

`shared/agents/seo-technical.md`

- lines 12-14: file paths only
- line 56: file paths only

`shared/agents/seo-visual.md`

- line 16: file paths only
- lines 36-37: file paths only

`shared/extensions/posthog/docs/POSTHOG-SETUP.md`

- lines 16-26:

  ````text
  - ```bash
  - ./extensions/posthog/install.sh
  - ```
  - 
  - On Windows, run `.\extensions\posthog\install.ps1` in PowerShell.
  - 
  - The `seo-posthog` skill and agent ship with the claude-seo plugin, so on a
  - plugin install the installer copies nothing; run it from the plugin or repository
  - folder. On a manual install (`~/.claude/skills/seo`) it copies the skill to
  - `~/.claude/skills/seo-posthog/` and the agent to `~/.claude/agents/seo-posthog.md`.
  - In both cases it then offers to register the MCP server with `claude mcp add`.
  + The author's install script is not in this copy and is not needed: connect the MCP
  + server as step 2 shows.
  ````

- line 30:

  ````text
  - Manual equivalent:
  + Run:
  ````

- line 42:

  ````text
  - above, and what the installer runs) it appears as `mcp__posthog__exec`;
  + above) it appears as `mcp__posthog__exec`;
  ````

- lines 68-73:

  ````text
  - ```bash
  - ./extensions/posthog/uninstall.sh
  - ```
  - 
  - On a manual install this removes the copied skill and agent. On a plugin install
  - both stay, because the plugin provides them. The MCP server registration is not
  + Remove this skill's folder. The MCP server registration is not
  ````


`shared/extensions/shopify/docs/SHOPIFY-SETUP.md`

- line 6: file paths only
- lines 22-34:

  ````text
  - ```bash
  - ./extensions/shopify/install.sh
  - .\extensions\shopify\install.ps1
  - ```
  - 
  - No API keys. The `seo-shopify` skill ships with the claude-seo plugin, so on a
  - plugin install the installer copies nothing; run it from the plugin or repository
  - folder. On a manual install (`~/.claude/skills/seo`) it copies the skill next to
  - the other skills with its launcher path rewritten. The scripts ship with
  - claude-seo already. In both cases it offers to create `.shopify-env` in the
  - current folder from the template, readable by you only (mode 0600), and never
  - overwrites an existing file. `uninstall.sh` removes the copied skill of a manual
  - install and leaves `.shopify-env` alone.
  + The author's install script is not in this copy and is not needed. No API keys.
  + Create `.shopify-env` in the current folder from the template
  + `shared/extensions/shopify/.shopify-env.example`, readable by you only (mode 0600).
  ````

- line 106: file paths only
- lines 115-117: file paths only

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


`shared/skills/seo-audit/SKILL.md`

- lines 22-24:

  ````text
  -    - Render the homepage once with `"${CLAUDE_PLUGIN_ROOT}/scripts/claude-seo" run render_page.py <url> --mode auto --output {domain}-audit/raw/homepage.html --json` and save the JSON response to `{domain}-audit/raw/homepage.json`.
  -    - Fetch `robots.txt` and run `"${CLAUDE_PLUGIN_ROOT}/scripts/claude-seo" run sitemap_discovery.py <url> --json`, saving outputs under `{domain}-audit/raw/`.
  -    - Crawl internal links (default `--max-pages 100`, ceiling `500`, `--max-depth 4`, `--timeout 15`, respecting robots.txt; pass `--max-pages 500` when a full 500-page ceiling is needed) with the bundled sequential bounded BFS crawler instead of writing ad-hoc throwaway crawlers: `"${CLAUDE_PLUGIN_ROOT}/scripts/claude-seo" run crawl_site.py <url> --output {domain}-audit/raw/crawl-summary.json --json`. For a Shopify storefront whose host has a Crawler Access signature in `.shopify-env` (`"${CLAUDE_PLUGIN_ROOT}/scripts/claude-seo" run shopify_env.py precheck <url>` reports `"mode": "signed"`), crawl with the seo-shopify extension (`extensions/shopify`) instead: uncapped, sitemap-complete, and its `summary.json` and `sample.json` replace the link crawl as subagent input.
  +    - Render the homepage once with `"shared/scripts/claude-seo" run render_page.py <url> --mode auto --output {domain}-audit/raw/homepage.html --json` and save the JSON response to `{domain}-audit/raw/homepage.json`.
  +    - Fetch `robots.txt` and run `"shared/scripts/claude-seo" run sitemap_discovery.py <url> --json`, saving outputs under `{domain}-audit/raw/`.
  +    - Crawl internal links (default `--max-pages 100`, ceiling `500`, `--max-depth 4`, `--timeout 15`, respecting robots.txt; pass `--max-pages 500` when a full 500-page ceiling is needed) with the bundled sequential bounded BFS crawler instead of writing ad-hoc throwaway crawlers: `"shared/scripts/claude-seo" run crawl_site.py <url> --output {domain}-audit/raw/crawl-summary.json --json`. For a Shopify storefront whose host has a Crawler Access signature in `.shopify-env` (`"shared/scripts/claude-seo" run shopify_env.py precheck <url>` reports `"mode": "signed"`), crawl with the seo-shopify extension (`../../../SKILL.md`) instead: uncapped, sitemap-complete, and its `summary.json` and `sample.json` replace the link crawl as subagent input.
  ````

- line 26: file paths only
- line 28:

  ````text
  - 2. **Detect business type**: analyze homepage signals per seo orchestrator
  + 2. **Detect business type**: analyze homepage signals per the "Industry Detection" section of `shared/skills/seo/SKILL.md`
  ````

- line 40: file paths only
- lines 43-44: file paths only
- line 46: file paths only
- line 49: file paths only
- lines 51-52:

  ````text
  - 5. **Score & synthesize** -- aggregate into SEO Health Score (0-100) using the weighted table below, apply the 10-principle synthesis framework, and verify every finding cites observed evidence.
  - 6. **Persist and validate audit artifacts** -- write all outputs under `{domain}-audit/`, then validate the envelope before reporting with `"${CLAUDE_PLUGIN_ROOT}/scripts/claude-seo" run validate_audit_data.py {domain}-audit/audit-data.json --output-dir {domain}-audit/ --json` (checks weighted score math, strict `null` precision for unmeasured keyword fields, and fix-kit placeholders; `google_report.py` also runs this check automatically). Numeric keyword metrics pass only when the keyword `data_source` names a measured tool: `gsc`, `google search console`, `search console`, `dataforseo`, `ahrefs`, `semrush`, `moz`, `se ranking`, `seranking`, `majestic`, `sistrix`, `google ads`, `keyword planner`, `bing webmaster`, `ga4` or `google analytics`. With any other source, leave the numeric fields `null`. `summary.health_score` must be a number or `"N/A"`.
  + 5. **Score & synthesize** -- aggregate into SEO Health Score (0-100) using the weighted table below, apply the 10-principle synthesis framework (`shared/skills/seo/references/thinking-framework.md`), and verify every finding cites observed evidence.
  + 6. **Persist and validate audit artifacts** -- write all outputs under `{domain}-audit/`, then validate the envelope before reporting with `"shared/scripts/claude-seo" run validate_audit_data.py {domain}-audit/audit-data.json --output-dir {domain}-audit/ --json` (checks weighted score math, strict `null` precision for unmeasured keyword fields, and fix-kit placeholders; `google_report.py` also runs this check automatically). Numeric keyword metrics pass only when the keyword `data_source` names a measured tool: `gsc`, `google search console`, `search console`, `dataforseo`, `ahrefs`, `semrush`, `moz`, `se ranking`, `seranking`, `majestic`, `sistrix`, `google ads`, `keyword planner`, `bing webmaster`, `ga4` or `google analytics`. With any other source, leave the numeric fields `null`. `summary.health_score` must be a number or `"N/A"`.
  ````

- line 58: file paths only
- line 73: file paths only
- line 75: file paths only
- line 79: file paths only
- line 183: file paths only
- line 187: file paths only
- line 191:

  ````text
  - If PostHog MCP tools (`mcp__posthog__exec` or `mcp__PostHog__exec`) are available, spawn the `seo-posthog` agent to enrich the audit with read-only HogQL analytics: organic sessions, top landing pages, conversion trends, and Core Web Vitals telemetry. Works alongside `seo-google` or as a GA4 alternative, and is constrained to read-only queries by `hooks/pretool-guard.py` on plugin installs.
  + If PostHog MCP tools (`mcp__posthog__exec` or `mcp__PostHog__exec`) are available, spawn the `seo-posthog` agent to enrich the audit with read-only HogQL analytics: organic sessions, top landing pages, conversion trends, and Core Web Vitals telemetry. Works alongside `seo-google` or as a GA4 alternative, and must run read-only queries only (the author's plugin enforces this with a hook that is not in this copy).
  ````

- line 199: file paths only

`shared/skills/seo-geo/references/google-ai-optimization-guide.md`

- line 108: file paths only
- line 118: file paths only
- line 122: file paths only
- line 128: file paths only
- line 149: file paths only

`shared/skills/seo-google/references/auth-setup.md`

- line 115: file paths only
- line 176: file paths only
- line 179: file paths only

`shared/skills/seo-images/SKILL.md`

- line 67: file paths only
- line 129: file paths only
- line 346: file paths only
- line 349: file paths only
- line 352: file paths only

`shared/skills/seo/SKILL.md`

- lines 18-24:

  ````text
  - `"${CLAUDE_PLUGIN_ROOT}/scripts/claude-seo" run <script.py>`. That is the single
  - canonical form used by every skill and agent. Claude Code expands
  - `${CLAUDE_PLUGIN_ROOT}` to the installed plugin directory, so the launcher is
  - found without any `PATH` entry; the repository ships no top-level `bin/`
  - directory because hosted marketplaces reject one. Repository users run
  - `./scripts/claude-seo`; manual installers rewrite the canonical form to
  - `"$HOME/.claude/skills/seo/scripts/claude-seo"`. Never invoke bundled scripts
  + `"shared/scripts/claude-seo" run <script.py>`. That is the single
  + canonical form used by every skill and agent. The path starts in this skill's own
  + folder. Never invoke bundled scripts
  ````

- line 75: file paths only
- line 78: file paths only
- line 80: file paths only
- line 90: file paths only
- lines 92-93: file paths only
- line 97: file paths only
- line 102: file paths only
- line 105: file paths only
- line 110: file paths only
- lines 268-269:

  ````text
  - 24. **seo-dataforseo** - Live SERP and keyword data via DataForSEO MCP (extension mirror)
  - 25. **seo-image-gen** - AI image generation for SEO assets (extension mirror)
  + 24. **seo-dataforseo** - Live SERP and keyword data via DataForSEO MCP (not in this copy)
  + 25. **seo-image-gen** - AI image generation for SEO assets (not in this copy)
  ````

- lines 276-277:

  ````text
  - The following ship in `extensions/` rather than `skills/` and require a separate
  - installer to activate (see each extension's `install.sh`/`install.ps1`):
  + These are add-ons in the author's repository. This copy is not the full suite
  + and does not hold most of them:
  ````

- lines 284-286:

  ````text
  - The seo-dataforseo, seo-image-gen, seo-bing, seo-shopify and seo-posthog skills
  - already ship in `skills/` as mirrors; their installers only add what the skill
  - needs (an MCP server, API keys, or a `.shopify-env` template).
  + Each needs what its own skill names (an MCP server, API keys,
  + or a `.shopify-env` file).
  ````

- lines 288-290:

  ````text
  - - **seo-firecrawl** -- Full-site crawling and site mapping via Firecrawl MCP. Install
  -   via `extensions/firecrawl/install.sh` (Unix) or `extensions/firecrawl/install.ps1`
  -   (Windows). Once installed, invoke via `/seo firecrawl <command>`.
  + - **seo-firecrawl** -- Full-site crawling and site mapping via Firecrawl MCP. Not in
  +   this copy. Once installed, invoke via `/seo firecrawl <command>`.
  ````

- lines 292-294:

  ````text
  -   alternative or complement. Install via
  -   `extensions/matomo/install.sh` (Unix) or `extensions/matomo/install.ps1`
  -   (Windows). Once installed, invoke via `/seo matomo <command>` or rely
  +   alternative or complement. In this copy
  +   only its helper `shared/agents/seo-matomo.md` is included. With the skill, invoke via `/seo matomo <command>` or rely
  ````

- lines 318-319:

  ````text
  - - `seo-dataforseo` -- Live SERP, keyword, backlink, local SEO data (extension, optional)
  - - `seo-image-gen` -- SEO image audit and generation plan (extension, optional; not spawned by `/seo audit`, delegate to it explicitly when an OG/social image audit is wanted)
  + - `seo-dataforseo` -- Live SERP, keyword, backlink, local SEO data (optional, not in this copy)
  + - `seo-image-gen` -- SEO image audit and generation plan (optional, not in this copy; not spawned by `/seo audit`, delegate to it explicitly when an OG/social image audit is wanted)
  ````


`shared/skills/seo/references/cwv-thresholds.md`

- line 100: file paths only
- lines 106-107:

  ````text
  - # Local Lighthouse (guarded bundled wrapper: pins lighthouse@13.5.0 and routes Chromium through url_safety.py + browser_proxy.py)
  - "${CLAUDE_PLUGIN_ROOT}/scripts/claude-seo" run lighthouse_agentic.py URL --local --categories performance,seo,accessibility,best-practices
  + # Lighthouse report the user ran and saved as JSON (--local is turned off in AgentTask's copy)
  + "shared/scripts/claude-seo" run lighthouse_agentic.py --from-json report.json --categories performance,seo,accessibility,best-practices
  ````

- line 112: file paths only

`shared/skills/seo/references/free-backlink-sources.md`

- line 44: file paths only
- line 56: file paths only
- line 69: file paths only
- line 80: file paths only
- line 88: file paths only

`shared/skills/seo/references/quality-gates.md`

- line 110: file paths only

`shared/skills/seo/references/schema-types.md`

- line 80: file paths only

`shared/skills/seo/references/thinking-framework-validate-act.md`

- line 56: file paths only

`shared/skills/seo/references/thinking-framework.md`

- line 28: file paths only
- line 33: file paths only
- line 97: file paths only

`LICENSE-UPSTREAM` and this file were added. Every other file is an unchanged copy.

## What was removed

Nothing was removed.

## Needs

- Python 3.11 to 3.14. `shared/scripts/claude-seo setup` makes a private Python environment and downloads the packages in `shared/requirements.txt` and, for page rendering, Chromium. The notice in `SKILL.md` tells the assistant to ask first.
- The scripts open the web pages you name.
- Google's PageSpeed service receives the page address when speed is measured.
- Google steps use your own Google API key, service account or sign-in. If none is set, the script can fall back to an existing Google Cloud command line sign-in on the computer, as `auth-setup.md` of the seo-google skill explains.
- `indexing_notify.py` tells Google that a page was updated or deleted, without a question of its own. Have the assistant ask you first.
- `keyword_discover.py --autocomplete` sends keywords to Google and DuckDuckGo; it is off unless asked for.
- Moz, Bing and Keywords Everywhere keys are optional.
- DataForSEO steps are optional and need a paid account.
- Matomo steps need your own Matomo site and access token.
- A signed Shopify crawl works only for a store you administer.
- The phrase list in `content_quality.py` draws on a Wikipedia page under CC BY-SA 4.0, credited in the file.
- Messages printed by the scripts may name install scripts of the author's repository that are not in this copy.
