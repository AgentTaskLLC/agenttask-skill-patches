# Using these results with other skills

The other SEO skills in this catalogue do not call Google themselves. They accept figures the user supplies. When this skill is set up, run the command here, save the JSON, and hand the file to the other skill.

| Other skill | Figure it accepts | Command (from this skill's folder) |
|---|---|---|
| `seo-technical-audit` | Core Web Vitals field data | `python3 scripts/pagespeed_check.py "https://{domain}" --crux-only --json` |
| `seo-technical-audit`, `seo-page` | Index status and Google's canonical | `python3 scripts/gsc_inspect.py "{url}" --json` |
| `seo-page` | Clicks, impressions, CTR, position for one page | `python3 scripts/gsc_query.py --property "{property}" --page "{url}" --page-match equals --days 28 --json` |
| `seo-content-audit` | Organic sessions by landing page | `python3 scripts/ga4_report.py --property {id} --report top-pages --days 28 --json` |
| `seo-drift` | Core Web Vitals over 25 weeks | `python3 scripts/crux_history.py "{url}" --json` |
| `seo-images` | Image savings from Lighthouse | `python3 scripts/pagespeed_check.py "{url}" --json` |
| `seo-geo` | Queries where Google showed an AI Overview with your page | `python3 scripts/gsc_query.py --property "{property}" --ai-overview --dimensions query,page --json` |
| `seo-keyword-cluster`, `seo-keyword-niche` | Search volume | `python3 scripts/keyword_planner.py volume "{kw1},{kw2}" --json` |

Reading the figures:

- Search Console shows the page as indexed but a crawl flagged `noindex`: the crawl is probably out of date.
- Search Console excludes a page a crawl calls healthy: look for a hidden indexing problem.
- Google's canonical differs from the page's own canonical on a high-traffic page: treat as critical.
- No Chrome field data for a site means low traffic, not an error.
- A missing Google figure never stops the other skill. Write "not supplied" and continue.

Adapted from the wiring in `AgriciDaniel/claude-seo` (MIT) and `seranking/seo-skills` (MIT).
