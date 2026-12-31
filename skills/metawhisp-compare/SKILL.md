---
name: compare
parent: best-aeo-skill
description: Head-to-head GEO Score comparison vs 2-5 competitors. Detects per-vector deltas, "they have / you don't" gaps, "you have / they don't" advantages, generates action sequence to leapfrog. Use when the user asks to "compare", "benchmark vs competitors", or "how do I beat X".
---

> Modified by AgentTask on 2026-12-31: missing audit scripts added, the absent compare script replaced by steps. See AGENTTASK-CHANGES.md.

# compare — sub-skill

Run GEO audits against you + 2-5 competitor URLs. Generate delta tables and action sequences.

## When to invoke
- "Compare my site vs competitor1.com and competitor2.com"
- "How do I beat competitor X on GEO?"
- "Benchmark my AI search visibility"

## Outputs
- Per-vector delta table (you vs each competitor)
- "They have, you don't" finding list
- "You have, they don't" finding list
- Recommended action sequence to overtake (sorted by impact)

## Inputs
- Your URL
- Competitor URLs (max 5)
- Profile: default, saas, ecommerce, publisher, local, agency, devtools or academic. Use the same one for every site.

## Run
Run the audit once per site, with the same profile:

```bash
python3 "<this skill's folder>/scripts/audit.py" --url https://yoursite.com --profile saas --format json
python3 "<this skill's folder>/scripts/audit.py" --url https://competitor1.com --profile saas --format json
```

Exit code 1 can simply mean that a critical finding exists; read the JSON before calling it a failure.

Then build the comparison yourself from the JSON:

1. Table: composite score and each vector for you and each competitor, with the difference.
2. "They have, you don't": findings on your page that a competitor's page does not have.
3. "You have, they don't": the reverse.
4. Action sequence: your gaps sorted by the projected impact in the audit, easiest first when equal.

If a site blocks the request, say so and leave its cells empty. Compare like with like: home page with home page, article with article.
