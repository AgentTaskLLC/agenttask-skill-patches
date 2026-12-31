---
name: audit
parent: best-aeo-skill
description: Run a full GEO audit on a URL. Computes 0-100 composite score across Technical/Citability/Schema/Entity vectors. Returns confidence-labeled findings. Use when the user asks to "audit", "check", "diagnose", or "score" a website's AI search visibility.
---

> Modified by AgentTask on 2026-12-31: missing audit scripts added, calls to a separate bestaeo command removed. See AGENTTASK-CHANGES.md.

# audit — sub-skill

Diagnose a URL's AI search visibility. Returns a 0–100 composite GEO Score with ranked, confidence-labeled findings.

## When to invoke
- "Audit https://example.com"
- "Run a GEO audit on my site"
- "Why isn't my site cited by ChatGPT?"
- "Check my AI search visibility"

## Inputs
- `--url <URL>` (required) — single page audit
- Several pages: run the command once per page, and ask first when there are more than 10
- `--profile [default|saas|ecommerce|publisher|local|agency|devtools|academic]`
- `--format [terminal|markdown|json]`

## Outputs
- Composite GEO Score (0-100) with band classification (Excellent/Good/Foundation/Critical)
- Per-vector breakdown
- Ranked findings with severity × confidence × projected impact
- A plain fix description for each finding

## Run
```bash
python3 "<this skill's folder>/scripts/audit.py" --url https://example.com --profile saas
```

## Implementation
See `scripts/audit.py`. It needs Python 3 and no packages. It fetches only the page being audited and that site's robots.txt and llms.txt. If it cannot run, read the page and those two files yourself and report per vector without a number.

This skill reports only. It changes nothing on the site.
