# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/AgriciDaniel/claude-seo
- Source: https://github.com/AgriciDaniel/claude-seo/tree/b209a0976b2bf5b1363c537c2505a53c2680316f/skills/seo
- Licence: MIT (full text in LICENSE-UPSTREAM, copied from `LICENSE`)
- Date: 2026-12-31

The author does not endorse AgentTask or this copy. Nobody at AgentTask has run this skill or its scripts.

## What changed

- A one-line notice that AgentTask modified the file was added below the front matter of `SKILL.md`.
- Files the skill needs from elsewhere in the author's repository were added under `shared/`, in the same layout.
- File paths in the text were rewritten to those places. `${CLAUDE_PLUGIN_ROOT}/scripts/claude-seo` is now `shared/scripts/claude-seo`, `${CLAUDE_PLUGIN_ROOT}/skills/<name>/` and `../<name>/` are now `shared/skills/<name>/` (or this skill's own folder), and `schema/` and `extensions/<name>/docs/` are under `shared/`. Paths that start with `references/` inside a file of `shared/skills/<name>/` belong to that folder.
- The `--local` option of `lighthouse_agentic.py` is turned off, because it downloads and runs an npm package each time. The text that used it now reads a report the user saved.
- Sentences that told the user to run the author's install scripts, which are not in this copy, were replaced with the manual step or a note.
- The prompts and texts in `shared/skills/seo-flow/references/` are by Daniel Agrici under CC BY 4.0, as each file says. Only the image address in `flow-framework.md` was changed there.
- The sync command of seo-flow is turned off: its script reads the GitHub command line sign-in and downloads new text into the skill.

### Files added (226)

Copied from the same repository and commit unless the line says otherwise. A file listed under "Lines changed" was edited after copying.

| File in this copy | Original path |
|---|---|
| `shared/agents/seo-agentic.md` | `agents/seo-agentic.md` |
| `shared/agents/seo-backlinks.md` | `agents/seo-backlinks.md` |
| `shared/agents/seo-cluster.md` | `agents/seo-cluster.md` |
| `shared/agents/seo-content.md` | `agents/seo-content.md` |
| `shared/agents/seo-drift.md` | `agents/seo-drift.md` |
| `shared/agents/seo-ecommerce.md` | `agents/seo-ecommerce.md` |
| `shared/agents/seo-flow.md` | `agents/seo-flow.md` |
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
| `shared/extensions/matomo/docs/MATOMO-SETUP.md` | `extensions/matomo/docs/MATOMO-SETUP.md` |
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
| `shared/scripts/content_humanize.py` | `scripts/content_humanize.py` |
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
| `shared/scripts/indexnow_submit.py` | `scripts/indexnow_submit.py` |
| `shared/scripts/iptc_ai_label.py` | `scripts/iptc_ai_label.py` |
| `shared/scripts/keyword_discover.py` | `scripts/keyword_discover.py` |
| `shared/scripts/keyword_planner.py` | `scripts/keyword_planner.py` |
| `shared/scripts/keywordseverywhere_api.py` | `scripts/keywordseverywhere_api.py` |
| `shared/scripts/lighthouse_agentic.py` | `scripts/lighthouse_agentic.py` |
| `shared/scripts/matomo_auth.py` | `scripts/matomo_auth.py` |
| `shared/scripts/matomo_report.py` | `scripts/matomo_report.py` |
| `shared/scripts/metadata_template.py` | `scripts/metadata_template.py` |
| `shared/scripts/moz_api.py` | `scripts/moz_api.py` |
| `shared/scripts/nlp_analyze.py` | `scripts/nlp_analyze.py` |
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
| `shared/scripts/youtube_search.py` | `scripts/youtube_search.py` |
| `shared/skills/seo-agentic/LICENSE.txt` | `skills/seo-agentic/LICENSE.txt` |
| `shared/skills/seo-agentic/SKILL.md` | `skills/seo-agentic/SKILL.md` |
| `shared/skills/seo-agentic/references/access-policy.md` | `skills/seo-agentic/references/access-policy.md` |
| `shared/skills/seo-agentic/references/agent-friendly-pages.md` | `skills/seo-agentic/references/agent-friendly-pages.md` |
| `shared/skills/seo-agentic/references/discovery-and-markdown.md` | `skills/seo-agentic/references/discovery-and-markdown.md` |
| `shared/skills/seo-agentic/references/lighthouse-agentic-category.md` | `skills/seo-agentic/references/lighthouse-agentic-category.md` |
| `shared/skills/seo-agentic/references/vendor-matrix.md` | `skills/seo-agentic/references/vendor-matrix.md` |
| `shared/skills/seo-agentic/references/webmcp.md` | `skills/seo-agentic/references/webmcp.md` |
| `shared/skills/seo-audit/LICENSE.txt` | `skills/seo-audit/LICENSE.txt` |
| `shared/skills/seo-audit/SKILL.md` | `skills/seo-audit/SKILL.md` |
| `shared/skills/seo-audit/references/audit-deliverables.md` | `skills/seo-audit/references/audit-deliverables.md` |
| `shared/skills/seo-backlinks/LICENSE.txt` | `skills/seo-backlinks/LICENSE.txt` |
| `shared/skills/seo-backlinks/SKILL.md` | `skills/seo-backlinks/SKILL.md` |
| `shared/skills/seo-bing/SKILL.md` | `skills/seo-bing/SKILL.md` |
| `shared/skills/seo-cluster/SKILL.md` | `skills/seo-cluster/SKILL.md` |
| `shared/skills/seo-cluster/references/execution-workflow.md` | `skills/seo-cluster/references/execution-workflow.md` |
| `shared/skills/seo-cluster/references/hub-spoke-architecture.md` | `skills/seo-cluster/references/hub-spoke-architecture.md` |
| `shared/skills/seo-cluster/references/serp-overlap-methodology.md` | `skills/seo-cluster/references/serp-overlap-methodology.md` |
| `shared/skills/seo-cluster/templates/cluster-map.html` | `skills/seo-cluster/templates/cluster-map.html` |
| `shared/skills/seo-competitor-pages/LICENSE.txt` | `skills/seo-competitor-pages/LICENSE.txt` |
| `shared/skills/seo-competitor-pages/SKILL.md` | `skills/seo-competitor-pages/SKILL.md` |
| `shared/skills/seo-content-brief/LICENSE.txt` | `skills/seo-content-brief/LICENSE.txt` |
| `shared/skills/seo-content-brief/SKILL.md` | `skills/seo-content-brief/SKILL.md` |
| `shared/skills/seo-content-brief/references/excluded-domains.md` | `skills/seo-content-brief/references/excluded-domains.md` |
| `shared/skills/seo-content-brief/references/keyword-density.md` | `skills/seo-content-brief/references/keyword-density.md` |
| `shared/skills/seo-content-brief/references/page-type-templates.md` | `skills/seo-content-brief/references/page-type-templates.md` |
| `shared/skills/seo-content/LICENSE.txt` | `skills/seo-content/LICENSE.txt` |
| `shared/skills/seo-content/SKILL.md` | `skills/seo-content/SKILL.md` |
| `shared/skills/seo-dataforseo/references/cost-tiers.md` | `skills/seo-dataforseo/references/cost-tiers.md` |
| `shared/skills/seo-drift/SKILL.md` | `skills/seo-drift/SKILL.md` |
| `shared/skills/seo-drift/references/comparison-rules.md` | `skills/seo-drift/references/comparison-rules.md` |
| `shared/skills/seo-ecommerce/SKILL.md` | `skills/seo-ecommerce/SKILL.md` |
| `shared/skills/seo-ecommerce/references/marketplace-endpoints.md` | `skills/seo-ecommerce/references/marketplace-endpoints.md` |
| `shared/skills/seo-ecommerce/references/ucp-universal-commerce-protocol.md` | `skills/seo-ecommerce/references/ucp-universal-commerce-protocol.md` |
| `shared/skills/seo-flow/SKILL.md` | `skills/seo-flow/SKILL.md` |
| `shared/skills/seo-flow/references/bibliography.md` | `skills/seo-flow/references/bibliography.md` |
| `shared/skills/seo-flow/references/flow-framework.md` | `skills/seo-flow/references/flow-framework.md` |
| `shared/skills/seo-flow/references/flow-prompts.lock` | `skills/seo-flow/references/flow-prompts.lock` |
| `shared/skills/seo-flow/references/prompts/README.md` | `skills/seo-flow/references/prompts/README.md` |
| `shared/skills/seo-flow/references/prompts/find/content-planning-for-topical-relevance-prompt.md` | `skills/seo-flow/references/prompts/find/content-planning-for-topical-relevance-prompt.md` |
| `shared/skills/seo-flow/references/prompts/find/content-prioritization-prompt.md` | `skills/seo-flow/references/prompts/find/content-prioritization-prompt.md` |
| `shared/skills/seo-flow/references/prompts/find/keyword-research-prompt.md` | `skills/seo-flow/references/prompts/find/keyword-research-prompt.md` |
| `shared/skills/seo-flow/references/prompts/find/keyword-variations-for-topical-relevance-prompt.md` | `skills/seo-flow/references/prompts/find/keyword-variations-for-topical-relevance-prompt.md` |
| `shared/skills/seo-flow/references/prompts/find/prompt-audience-avatar.md` | `skills/seo-flow/references/prompts/find/prompt-audience-avatar.md` |
| `shared/skills/seo-flow/references/prompts/leverage/backlink-competition-prompt.md` | `skills/seo-flow/references/prompts/leverage/backlink-competition-prompt.md` |
| `shared/skills/seo-flow/references/prompts/local/ai-homepage-rewrite-prompt.md` | `skills/seo-flow/references/prompts/local/ai-homepage-rewrite-prompt.md` |
| `shared/skills/seo-flow/references/prompts/local/claude-deep-research-prompt.md` | `skills/seo-flow/references/prompts/local/claude-deep-research-prompt.md` |
| `shared/skills/seo-flow/references/prompts/local/gbp-categories-prompt.md` | `skills/seo-flow/references/prompts/local/gbp-categories-prompt.md` |
| `shared/skills/seo-flow/references/prompts/local/gbp-description-claude-prompt-1.md` | `skills/seo-flow/references/prompts/local/gbp-description-claude-prompt-1.md` |
| `shared/skills/seo-flow/references/prompts/local/gbp-description-claude-prompt-2.md` | `skills/seo-flow/references/prompts/local/gbp-description-claude-prompt-2.md` |
| `shared/skills/seo-flow/references/prompts/local/gbp-description-claude-prompt-3.md` | `skills/seo-flow/references/prompts/local/gbp-description-claude-prompt-3.md` |
| `shared/skills/seo-flow/references/prompts/local/gbp-services-prompt.md` | `skills/seo-flow/references/prompts/local/gbp-services-prompt.md` |
| `shared/skills/seo-flow/references/prompts/local/prompt-generating-a-meta-description.md` | `skills/seo-flow/references/prompts/local/prompt-generating-a-meta-description.md` |
| `shared/skills/seo-flow/references/prompts/local/prompt-generating-a-title-tag.md` | `skills/seo-flow/references/prompts/local/prompt-generating-a-title-tag.md` |
| `shared/skills/seo-flow/references/prompts/local/prompt-rewriting-existing-homepage.md` | `skills/seo-flow/references/prompts/local/prompt-rewriting-existing-homepage.md` |
| `shared/skills/seo-flow/references/prompts/local/prompt-rewriting-existing-service-page.md` | `skills/seo-flow/references/prompts/local/prompt-rewriting-existing-service-page.md` |
| `shared/skills/seo-flow/references/prompts/optimize/ai-detector-test-follow-up-prompt.md` | `skills/seo-flow/references/prompts/optimize/ai-detector-test-follow-up-prompt.md` |
| `shared/skills/seo-flow/references/prompts/optimize/ai-supporting-pages-rewrite-prompt.md` | `skills/seo-flow/references/prompts/optimize/ai-supporting-pages-rewrite-prompt.md` |
| `shared/skills/seo-flow/references/prompts/optimize/basic-prompt.md` | `skills/seo-flow/references/prompts/optimize/basic-prompt.md` |
| `shared/skills/seo-flow/references/prompts/optimize/blog-post-outline-prompt.md` | `skills/seo-flow/references/prompts/optimize/blog-post-outline-prompt.md` |
| `shared/skills/seo-flow/references/prompts/optimize/blog-post-writing-prompt.md` | `skills/seo-flow/references/prompts/optimize/blog-post-writing-prompt.md` |
| `shared/skills/seo-flow/references/prompts/optimize/claude-prompt-1.md` | `skills/seo-flow/references/prompts/optimize/claude-prompt-1.md` |
| `shared/skills/seo-flow/references/prompts/optimize/claude-prompt-2.md` | `skills/seo-flow/references/prompts/optimize/claude-prompt-2.md` |
| `shared/skills/seo-flow/references/prompts/optimize/ctr-audit-prompt.md` | `skills/seo-flow/references/prompts/optimize/ctr-audit-prompt.md` |
| `shared/skills/seo-flow/references/prompts/optimize/follow-up-prompt-1.md` | `skills/seo-flow/references/prompts/optimize/follow-up-prompt-1.md` |
| `shared/skills/seo-flow/references/prompts/optimize/follow-up-prompt-2.md` | `skills/seo-flow/references/prompts/optimize/follow-up-prompt-2.md` |
| `shared/skills/seo-flow/references/prompts/optimize/follow-up-prompt.md` | `skills/seo-flow/references/prompts/optimize/follow-up-prompt.md` |
| `shared/skills/seo-flow/references/prompts/optimize/paa-question-rewording-prompt.md` | `skills/seo-flow/references/prompts/optimize/paa-question-rewording-prompt.md` |
| `shared/skills/seo-flow/references/prompts/optimize/prompt-core-30-content-audit.md` | `skills/seo-flow/references/prompts/optimize/prompt-core-30-content-audit.md` |
| `shared/skills/seo-flow/references/prompts/optimize/property-content-with-authority-audit-prompt.md` | `skills/seo-flow/references/prompts/optimize/property-content-with-authority-audit-prompt.md` |
| `shared/skills/seo-flow/references/prompts/optimize/reddit-claude-prompt.md` | `skills/seo-flow/references/prompts/optimize/reddit-claude-prompt.md` |
| `shared/skills/seo-flow/references/prompts/optimize/schema-prompt-1.md` | `skills/seo-flow/references/prompts/optimize/schema-prompt-1.md` |
| `shared/skills/seo-flow/references/prompts/optimize/step-1-the-chatgpt-discovery-prompt.md` | `skills/seo-flow/references/prompts/optimize/step-1-the-chatgpt-discovery-prompt.md` |
| `shared/skills/seo-flow/references/prompts/optimize/step-2-the-follow-up-qualifying-prompt.md` | `skills/seo-flow/references/prompts/optimize/step-2-the-follow-up-qualifying-prompt.md` |
| `shared/skills/seo-flow/references/prompts/optimize/technical-audit-prompt.md` | `skills/seo-flow/references/prompts/optimize/technical-audit-prompt.md` |
| `shared/skills/seo-flow/references/prompts/optimize/visibility-follow-up-prompt.md` | `skills/seo-flow/references/prompts/optimize/visibility-follow-up-prompt.md` |
| `shared/skills/seo-flow/references/prompts/optimize/visiblity-prompt.md` | `skills/seo-flow/references/prompts/optimize/visiblity-prompt.md` |
| `shared/skills/seo-flow/references/prompts/win/bofu-page-brief-generator.md` | `skills/seo-flow/references/prompts/win/bofu-page-brief-generator.md` |
| `shared/skills/seo-flow/references/prompts/win/conversion-audit-prompt.md` | `skills/seo-flow/references/prompts/win/conversion-audit-prompt.md` |
| `shared/skills/seo-flow/references/prompts/win/dual-surface-content-scorecard.md` | `skills/seo-flow/references/prompts/win/dual-surface-content-scorecard.md` |
| `shared/skills/seo-geo/LICENSE.txt` | `skills/seo-geo/LICENSE.txt` |
| `shared/skills/seo-geo/SKILL.md` | `skills/seo-geo/SKILL.md` |
| `shared/skills/seo-geo/references/google-ai-optimization-guide.md` | `skills/seo-geo/references/google-ai-optimization-guide.md` |
| `shared/skills/seo-geo/references/live-visibility-and-entity.md` | `skills/seo-geo/references/live-visibility-and-entity.md` |
| `shared/skills/seo-geo/references/llmstxt-evidence.md` | `skills/seo-geo/references/llmstxt-evidence.md` |
| `shared/skills/seo-google/LICENSE.txt` | `skills/seo-google/LICENSE.txt` |
| `shared/skills/seo-google/SKILL.md` | `skills/seo-google/SKILL.md` |
| `shared/skills/seo-google/assets/templates/cwv-audit-report.md` | `skills/seo-google/assets/templates/cwv-audit-report.md` |
| `shared/skills/seo-google/assets/templates/gsc-performance-report.md` | `skills/seo-google/assets/templates/gsc-performance-report.md` |
| `shared/skills/seo-google/assets/templates/indexation-status-report.md` | `skills/seo-google/assets/templates/indexation-status-report.md` |
| `shared/skills/seo-google/references/auth-setup.md` | `skills/seo-google/references/auth-setup.md` |
| `shared/skills/seo-google/references/crux-history-api.md` | `skills/seo-google/references/crux-history-api.md` |
| `shared/skills/seo-google/references/dma-consent-mode-v2.md` | `skills/seo-google/references/dma-consent-mode-v2.md` |
| `shared/skills/seo-google/references/ga4-data-api.md` | `skills/seo-google/references/ga4-data-api.md` |
| `shared/skills/seo-google/references/indexing-api.md` | `skills/seo-google/references/indexing-api.md` |
| `shared/skills/seo-google/references/keyword-planner-api.md` | `skills/seo-google/references/keyword-planner-api.md` |
| `shared/skills/seo-google/references/nlp-api.md` | `skills/seo-google/references/nlp-api.md` |
| `shared/skills/seo-google/references/pagespeed-crux-api.md` | `skills/seo-google/references/pagespeed-crux-api.md` |
| `shared/skills/seo-google/references/rate-limits-quotas.md` | `skills/seo-google/references/rate-limits-quotas.md` |
| `shared/skills/seo-google/references/search-console-api.md` | `skills/seo-google/references/search-console-api.md` |
| `shared/skills/seo-google/references/supplementary-apis.md` | `skills/seo-google/references/supplementary-apis.md` |
| `shared/skills/seo-google/references/youtube-api.md` | `skills/seo-google/references/youtube-api.md` |
| `shared/skills/seo-hreflang/LICENSE.txt` | `skills/seo-hreflang/LICENSE.txt` |
| `shared/skills/seo-hreflang/SKILL.md` | `skills/seo-hreflang/SKILL.md` |
| `shared/skills/seo-hreflang/references/content-parity.md` | `skills/seo-hreflang/references/content-parity.md` |
| `shared/skills/seo-hreflang/references/cultural-profiles.md` | `skills/seo-hreflang/references/cultural-profiles.md` |
| `shared/skills/seo-hreflang/references/locale-formats.md` | `skills/seo-hreflang/references/locale-formats.md` |
| `shared/skills/seo-hreflang/references/machine-translation-qa.md` | `skills/seo-hreflang/references/machine-translation-qa.md` |
| `shared/skills/seo-images/LICENSE.txt` | `skills/seo-images/LICENSE.txt` |
| `shared/skills/seo-images/SKILL.md` | `skills/seo-images/SKILL.md` |
| `shared/skills/seo-local/LICENSE.txt` | `skills/seo-local/LICENSE.txt` |
| `shared/skills/seo-local/SKILL.md` | `skills/seo-local/SKILL.md` |
| `shared/skills/seo-maps/LICENSE.txt` | `skills/seo-maps/LICENSE.txt` |
| `shared/skills/seo-maps/SKILL.md` | `skills/seo-maps/SKILL.md` |
| `shared/skills/seo-matomo/SKILL.md` | `extensions/matomo/skills/seo-matomo/SKILL.md` |
| `shared/skills/seo-page/LICENSE.txt` | `skills/seo-page/LICENSE.txt` |
| `shared/skills/seo-page/SKILL.md` | `skills/seo-page/SKILL.md` |
| `shared/skills/seo-plan/LICENSE.txt` | `skills/seo-plan/LICENSE.txt` |
| `shared/skills/seo-plan/SKILL.md` | `skills/seo-plan/SKILL.md` |
| `shared/skills/seo-plan/assets/agency.md` | `skills/seo-plan/assets/agency.md` |
| `shared/skills/seo-plan/assets/ecommerce.md` | `skills/seo-plan/assets/ecommerce.md` |
| `shared/skills/seo-plan/assets/generic.md` | `skills/seo-plan/assets/generic.md` |
| `shared/skills/seo-plan/assets/local-service.md` | `skills/seo-plan/assets/local-service.md` |
| `shared/skills/seo-plan/assets/publisher.md` | `skills/seo-plan/assets/publisher.md` |
| `shared/skills/seo-plan/assets/saas.md` | `skills/seo-plan/assets/saas.md` |
| `shared/skills/seo-posthog/SKILL.md` | `skills/seo-posthog/SKILL.md` |
| `shared/skills/seo-programmatic/LICENSE.txt` | `skills/seo-programmatic/LICENSE.txt` |
| `shared/skills/seo-programmatic/SKILL.md` | `skills/seo-programmatic/SKILL.md` |
| `shared/skills/seo-schema/LICENSE.txt` | `skills/seo-schema/LICENSE.txt` |
| `shared/skills/seo-schema/SKILL.md` | `skills/seo-schema/SKILL.md` |
| `shared/skills/seo-schema/references/deprecated-types-2024-2026.md` | `skills/seo-schema/references/deprecated-types-2024-2026.md` |
| `shared/skills/seo-shopify/SKILL.md` | `skills/seo-shopify/SKILL.md` |
| `shared/skills/seo-sitemap/LICENSE.txt` | `skills/seo-sitemap/LICENSE.txt` |
| `shared/skills/seo-sitemap/SKILL.md` | `skills/seo-sitemap/SKILL.md` |
| `shared/skills/seo-sxo/SKILL.md` | `skills/seo-sxo/SKILL.md` |
| `shared/skills/seo-sxo/references/page-type-taxonomy.md` | `skills/seo-sxo/references/page-type-taxonomy.md` |
| `shared/skills/seo-sxo/references/persona-scoring.md` | `skills/seo-sxo/references/persona-scoring.md` |
| `shared/skills/seo-sxo/references/user-story-framework.md` | `skills/seo-sxo/references/user-story-framework.md` |
| `shared/skills/seo-sxo/references/wireframe-templates.md` | `skills/seo-sxo/references/wireframe-templates.md` |
| `shared/skills/seo-technical/LICENSE.txt` | `skills/seo-technical/LICENSE.txt` |
| `shared/skills/seo-technical/SKILL.md` | `skills/seo-technical/SKILL.md` |
| `shared/skills/seo-technical/references/stack-cve-exposure.md` | `skills/seo-technical/references/stack-cve-exposure.md` |

### Lines changed

Line numbers are those of the original file.

`SKILL.md`

- after line 12: the notice line was added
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
  + These are add-ons in the author's repository. This copy holds seo-bing, seo-matomo,
  + seo-posthog and seo-shopify only:
  ````

- lines 284-286:

  ````text
  - The seo-dataforseo, seo-image-gen, seo-bing, seo-shopify and seo-posthog skills
  - already ship in `skills/` as mirrors; their installers only add what the skill
  - needs (an MCP server, API keys, or a `.shopify-env` template).
  + The four included add-ons need only what each skill names (an MCP server, API keys,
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
  +   alternative or complement. In this copy:
  +   `shared/skills/seo-matomo/SKILL.md`. Invoke via `/seo matomo <command>` or rely
  ````

- lines 318-319:

  ````text
  - - `seo-dataforseo` -- Live SERP, keyword, backlink, local SEO data (extension, optional)
  - - `seo-image-gen` -- SEO image audit and generation plan (extension, optional; not spawned by `/seo audit`, delegate to it explicitly when an OG/social image audit is wanted)
  + - `seo-dataforseo` -- Live SERP, keyword, backlink, local SEO data (optional, not in this copy)
  + - `seo-image-gen` -- SEO image audit and generation plan (optional, not in this copy; not spawned by `/seo audit`, delegate to it explicitly when an OG/social image audit is wanted)
  ````


`references/cwv-thresholds.md`

- line 100: file paths only
- lines 106-107:

  ````text
  - # Local Lighthouse (guarded bundled wrapper: pins lighthouse@13.5.0 and routes Chromium through url_safety.py + browser_proxy.py)
  - "${CLAUDE_PLUGIN_ROOT}/scripts/claude-seo" run lighthouse_agentic.py URL --local --categories performance,seo,accessibility,best-practices
  + # Lighthouse report the user ran and saved as JSON (--local is turned off in AgentTask's copy)
  + "shared/scripts/claude-seo" run lighthouse_agentic.py --from-json report.json --categories performance,seo,accessibility,best-practices
  ````

- line 112: file paths only

`references/free-backlink-sources.md`

- line 44: file paths only
- line 56: file paths only
- line 69: file paths only
- line 80: file paths only
- line 88: file paths only

`references/quality-gates.md`

- line 110: file paths only

`references/schema-types.md`

- line 80: file paths only

`references/thinking-framework-validate-act.md`

- line 56: file paths only

`references/thinking-framework.md`

- line 28: file paths only
- line 33: file paths only
- line 97: file paths only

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

`shared/agents/seo-flow.md`

- line 14: file paths only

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


`shared/skills/seo-agentic/SKILL.md`

- line 46: file paths only
- line 53: file paths only
- line 58: file paths only
- lines 122-125: file paths only
- line 189:

  ````text
  - | PSI quota exceeded or no key | Say so, suggest configuring a Google API key (`/seo google setup`), and continue with steps 2 and 3. Offer a local run through the guarded bundled script (pins `lighthouse@13.5.0` and routes Chromium through `url_safety.py` and `browser_proxy.py`): `"${CLAUDE_PLUGIN_ROOT}/scripts/claude-seo" run lighthouse_agentic.py <url> --local`. |
  + | PSI quota exceeded or no key | Say so, suggest configuring a Google API key (`/seo google setup`), and continue with steps 2 and 3. Or ask the user to run Lighthouse 13.2 or newer (for example in Chrome DevTools) and save the report as JSON, then read it with `"shared/scripts/claude-seo" run lighthouse_agentic.py --from-json report.json`. |
  ````


`shared/skills/seo-agentic/references/agent-friendly-pages.md`

- line 99: file paths only
- line 102: file paths only
- line 105: file paths only

`shared/skills/seo-agentic/references/discovery-and-markdown.md`

- line 10:

  ````text
  - `references/llmstxt-evidence.md`, for the citation evidence).
  + `shared/skills/seo-geo/references/llmstxt-evidence.md`, for the citation evidence).
  ````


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
  +    - Crawl internal links (default `--max-pages 100`, ceiling `500`, `--max-depth 4`, `--timeout 15`, respecting robots.txt; pass `--max-pages 500` when a full 500-page ceiling is needed) with the bundled sequential bounded BFS crawler instead of writing ad-hoc throwaway crawlers: `"shared/scripts/claude-seo" run crawl_site.py <url> --output {domain}-audit/raw/crawl-summary.json --json`. For a Shopify storefront whose host has a Crawler Access signature in `.shopify-env` (`"shared/scripts/claude-seo" run shopify_env.py precheck <url>` reports `"mode": "signed"`), crawl with the seo-shopify extension (`shared/skills/seo-shopify/SKILL.md`) instead: uncapped, sitemap-complete, and its `summary.json` and `sample.json` replace the link crawl as subagent input.
  ````

- line 26: file paths only
- line 28:

  ````text
  - 2. **Detect business type**: analyze homepage signals per seo orchestrator
  + 2. **Detect business type**: analyze homepage signals per the "Industry Detection" section of `../../../SKILL.md`
  ````

- line 40: file paths only
- lines 43-44: file paths only
- line 46: file paths only
- line 49: file paths only
- lines 51-52:

  ````text
  - 5. **Score & synthesize** -- aggregate into SEO Health Score (0-100) using the weighted table below, apply the 10-principle synthesis framework, and verify every finding cites observed evidence.
  - 6. **Persist and validate audit artifacts** -- write all outputs under `{domain}-audit/`, then validate the envelope before reporting with `"${CLAUDE_PLUGIN_ROOT}/scripts/claude-seo" run validate_audit_data.py {domain}-audit/audit-data.json --output-dir {domain}-audit/ --json` (checks weighted score math, strict `null` precision for unmeasured keyword fields, and fix-kit placeholders; `google_report.py` also runs this check automatically). Numeric keyword metrics pass only when the keyword `data_source` names a measured tool: `gsc`, `google search console`, `search console`, `dataforseo`, `ahrefs`, `semrush`, `moz`, `se ranking`, `seranking`, `majestic`, `sistrix`, `google ads`, `keyword planner`, `bing webmaster`, `ga4` or `google analytics`. With any other source, leave the numeric fields `null`. `summary.health_score` must be a number or `"N/A"`.
  + 5. **Score & synthesize** -- aggregate into SEO Health Score (0-100) using the weighted table below, apply the 10-principle synthesis framework (`../../../references/thinking-framework.md`), and verify every finding cites observed evidence.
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

`shared/skills/seo-backlinks/SKILL.md`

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

`shared/skills/seo-bing/SKILL.md`

- line 9:

  ````text
  - compatibility: "Requires BING_WEBMASTER_API_KEY and (optionally) INDEXNOW_KEY in ~/.config/claude-seo/bing-webmaster.json (or $CLAUDE_SEO_PROFILE_DIR/bing-webmaster.json; env vars override). The skill ships with the claude-seo plugin; run extensions/bing-webmaster/install.sh once to store the keys."
  + compatibility: "Requires BING_WEBMASTER_API_KEY and (optionally) INDEXNOW_KEY in ~/.config/claude-seo/bing-webmaster.json (or $CLAUDE_SEO_PROFILE_DIR/bing-webmaster.json; env vars override). Write the keys into that file once, readable by you only."
  ````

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

`shared/skills/seo-cluster/SKILL.md`

- line 25:

  ````text
  - **Scripts:** Located at the plugin root `scripts/` directory.
  + **Scripts:** Located in this skill's `shared/scripts/` directory.
  ````

- line 47: file paths only
- line 113: file paths only
- line 358: file paths only

`shared/skills/seo-content-brief/SKILL.md`

- line 134: file paths only

`shared/skills/seo-content/SKILL.md`

- line 39: file paths only
- lines 146-147: file paths only
- line 168: file paths only
- line 200: file paths only
- line 214: file paths only

`shared/skills/seo-dataforseo/references/cost-tiers.md`

- line 35: file paths only
- line 48: file paths only
- line 52:

  ````text
  - 5. After the call completes: on Claude Code plugin installs the `PostToolUse` hook (`hooks/pretool-guard.py`) logs the estimated spend automatically, so do NOT log it again or spend is double-counted. Only on manual installs or harnesses without `hooks/hooks.json`, log it yourself: `"${CLAUDE_PLUGIN_ROOT}/scripts/claude-seo" run dataforseo_costs.py log <endpoint> <cost>`
  + 5. After the call completes: log the estimated spend yourself: `"shared/scripts/claude-seo" run dataforseo_costs.py log <endpoint> <cost>`
  ````


`shared/skills/seo-drift/SKILL.md`

- lines 98-100: file paths only
- lines 106-107: file paths only
- lines 129-131: file paths only
- line 138: file paths only
- lines 149-150: file paths only
- line 195: file paths only

`shared/skills/seo-ecommerce/SKILL.md`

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

`shared/skills/seo-ecommerce/references/marketplace-endpoints.md`

- line 114: file paths only
- line 118: file paths only

`shared/skills/seo-flow/SKILL.md`

- line 42:

  ````text
  - | `/seo flow sync` | Pull latest prompt files from github.com/AgriciDaniel/flow |
  + | `/seo flow sync` | Turned off in this copy; newer prompts are at github.com/AgriciDaniel/flow |
  ````

- lines 85-87:

  ````text
  - 1. Run: `"${CLAUDE_PLUGIN_ROOT}/scripts/claude-seo" run sync_flow.py`
  - 2. Display the JSON summary (files added, updated, unchanged)
  - 3. Show attribution notice after sync completes
  + 1. Say that syncing is turned off in this copy, and point to github.com/AgriciDaniel/flow for newer prompts
  ````

- lines 133-136:

  ````text
  - | `references/flow-framework.md` missing | "FLOW reference files not synced. Run: `/seo flow sync`" |
  - | Prompt file missing | "Run `/seo flow sync` to pull the latest prompts from the FLOW repo." |
  - | `sync_flow.py` network error | Display the script's stderr. Check rate limits: `gh api rate_limit`. |
  - | `sync_flow.py` auth error | Run `gh auth login` then retry. |
  + | `references/flow-framework.md` missing | "FLOW reference files are missing. Reinstall this skill." |
  + | Prompt file missing | "The prompt file is missing. Reinstall this skill." |
  ````


`shared/skills/seo-flow/references/flow-framework.md`

- line 10:

  ````text
  - ![Claude SEO 10-principle methodology: PERCEIVE, ANALYZE, VALIDATE, ACT](../../../assets/framework.svg)
  + ![Claude SEO 10-principle methodology: PERCEIVE, ANALYZE, VALIDATE, ACT](https://github.com/AgriciDaniel/claude-seo/blob/b209a0976b2bf5b1363c537c2505a53c2680316f/assets/framework.svg)
  ````


`shared/skills/seo-geo/SKILL.md`

- line 339: file paths only

`shared/skills/seo-geo/references/google-ai-optimization-guide.md`

- line 108: file paths only
- line 118: file paths only
- line 122: file paths only
- line 128: file paths only
- line 149: file paths only

`shared/skills/seo-google/SKILL.md`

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

`shared/skills/seo-google/references/auth-setup.md`

- line 115: file paths only
- line 176: file paths only
- line 179: file paths only

`shared/skills/seo-hreflang/references/machine-translation-qa.md`

- line 45: file paths only

`shared/skills/seo-images/SKILL.md`

- line 67: file paths only
- line 129: file paths only
- line 346: file paths only
- line 349: file paths only
- line 352: file paths only

`shared/skills/seo-local/SKILL.md`

- line 61: file paths only
- line 165: file paths only
- line 182: file paths only
- line 189: file paths only
- lines 243-246: file paths only

`shared/skills/seo-maps/SKILL.md`

- line 54: file paths only
- line 59: file paths only
- lines 75-76: file paths only
- line 109: file paths only
- line 144: file paths only
- line 174: file paths only
- line 212: file paths only
- lines 230-236: file paths only

`shared/skills/seo-matomo/SKILL.md`

- line 6:

  ````text
  - compatibility: "Requires a Matomo instance URL and API token in matomo.json (0600) in the profile directory (CLAUDE_SEO_PROFILE_DIR, default ~/.config/claude-seo/), or MATOMO_URL / MATOMO_API_TOKEN / MATOMO_SITE_ID in the environment. Run extensions/matomo/install.sh to configure."
  + compatibility: "Requires a Matomo instance URL and API token in matomo.json (0600) in the profile directory (CLAUDE_SEO_PROFILE_DIR, default ~/.config/claude-seo/), or MATOMO_URL / MATOMO_API_TOKEN / MATOMO_SITE_ID in the environment. Run matomo_auth.py --setup to see how to configure it."
  ````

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


`shared/skills/seo-page/SKILL.md`

- line 22: file paths only
- line 26: file paths only
- line 29: file paths only
- line 66:

  ````text
  - - The length thresholds (`thresholds`, from quality-gates.md) are
  + - The length thresholds (`thresholds`, from `../../../references/quality-gates.md`) are
  ````

- line 73:

  ````text
  -   page type minimum in quality-gates.md yourself.
  +   page type minimum in `../../../references/quality-gates.md` yourself.
  ````

- lines 83-84:

  ````text
  - - Title tag: 30-60 characters (see quality-gates.md), includes primary keyword, unique
  - - Meta description: 120-160 characters (see quality-gates.md), compelling, includes keyword
  + - Title tag: 30-60 characters (see `../../../references/quality-gates.md`), includes primary keyword, unique
  + - Meta description: 120-160 characters (see `../../../references/quality-gates.md`), compelling, includes keyword
  ````

- line 86: file paths only
- line 99:

  ````text
  - - Word count vs page type minimums (see quality-gates.md)
  + - Word count vs page type minimums (see `../../../references/quality-gates.md`)
  ````

- line 123: file paths only

`shared/skills/seo-plan/assets/ecommerce.md`

- line 57: file paths only

`shared/skills/seo-posthog/SKILL.md`

- line 8:

  ````text
  - compatibility: "Requires the PostHog MCP server (https://mcp.posthog.com/mcp) connected to Claude Code. No local credentials are stored by this extension. The skill and agent ship with the claude-seo plugin; extensions/posthog/install.sh registers the MCP server and, on a manual install, also copies both."
  + compatibility: "Requires the PostHog MCP server (https://mcp.posthog.com/mcp) connected to Claude Code. No local credentials are stored by this extension. Register the MCP server with: claude mcp add --transport http posthog https://mcp.posthog.com/mcp"
  ````

- lines 19-21:

  ````text
  - - The skill and the `seo-posthog` agent ship with the claude-seo plugin. Run
  -   `extensions/posthog/install.sh` (or `install.ps1`) to register the MCP
  -   server; on a manual install it also copies the skill and agent.
  + - Register the MCP server once:
  +   `claude mcp add --transport http posthog https://mcp.posthog.com/mcp`.
  ````

- line 58: file paths only
- line 81: file paths only

`shared/skills/seo-programmatic/SKILL.md`

- line 119: file paths only

`shared/skills/seo-schema/SKILL.md`

- line 19: file paths only
- line 46: file paths only
- line 54: file paths only

`shared/skills/seo-shopify/SKILL.md`

- line 47: file paths only
- line 70: file paths only
- line 154: file paths only

`shared/skills/seo-sitemap/SKILL.md`

- line 24: file paths only
- line 113: file paths only

`shared/skills/seo-sxo/SKILL.md`

- lines 43-44: file paths only
- line 244: file paths only

`shared/skills/seo-technical/SKILL.md`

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


`shared/skills/seo-technical/references/stack-cve-exposure.md`

- line 56: file paths only
- line 95:

  ````text
  - - SECURITY.md and the `CLAUDE_SEO_LOCAL_TARGETS` allowlist for pre-deployment
  + - [SECURITY.md](https://github.com/AgriciDaniel/claude-seo/blob/b209a0976b2bf5b1363c537c2505a53c2680316f/SECURITY.md) and the `CLAUDE_SEO_LOCAL_TARGETS` allowlist for pre-deployment
  ````


`LICENSE-UPSTREAM` and this file were added. Every other file is an unchanged copy.

## What was removed

- Not included: the add-ons DataForSEO, image generation, Firecrawl, Ahrefs, Profound, SE Ranking and Unlighthouse. They need a paid or separate service, or download and run a program on every use.
- Not included: `scripts/sync_flow.py` and the author's own release and check scripts.

## Needs

- Python 3.11 to 3.14. `shared/scripts/claude-seo setup` makes a private Python environment and downloads the packages in `shared/requirements.txt` and, for page rendering, Chromium. The notice in `SKILL.md` tells the assistant to ask first.
- The scripts open the web pages you name.
- Google's PageSpeed service receives the page address when speed is measured.
- Google steps use your own Google API key, service account or sign-in. If none is set, the script can fall back to an existing Google Cloud command line sign-in on the computer, as `auth-setup.md` of the seo-google skill explains.
- `indexing_notify.py` tells Google that a page was updated or deleted, without a question of its own. Have the assistant ask you first.
- `keyword_discover.py --autocomplete` sends keywords to Google and DuckDuckGo; it is off unless asked for.
- `indexnow_submit.py` sends page addresses to api.indexnow.org.
- Moz, Bing and Keywords Everywhere keys are optional.
- DataForSEO steps are optional and need a paid account.
- Matomo steps need your own Matomo site and access token.
- A signed Shopify crawl works only for a store you administer.
- The phrase list in `content_quality.py` draws on a Wikipedia page under CC BY-SA 4.0, credited in the file.
- Messages printed by the scripts may name install scripts of the author's repository that are not in this copy.
