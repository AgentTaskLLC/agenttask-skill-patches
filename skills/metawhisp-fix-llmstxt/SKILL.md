---
name: fix-llmstxt
parent: best-aeo-skill
description: Generate /llms.txt per llmstxt.org spec. Creates AI-engine catalog with H1, summary, primary pages, optional reference. Use when the user asks for "llms.txt", "AI catalog", or "llmstxt spec".
---

> Modified by AgentTask on 2026-12-31: the absent generator script replaced by steps the assistant does. See AGENTTASK-CHANGES.md.

# fix-llmstxt — sub-skill

Generate a llmstxt.org-compliant `/llms.txt` for the site.

## When to invoke
- "Generate llms.txt for my site"
- "Create an AI catalog file"
- "Add llmstxt.org-compliant index"

## Output structure
```
# {Site Name}
> {1-3 sentence summary}

{Optional 2-paragraph context}

## Primary pages
- [Title](URL): {summary}
- ...

## Optional reference
- [Title](URL): {summary}
```

## Heuristics
- Pulls H1 + meta description for site-level header
- Categorizes pages by URL pattern (home, product, docs, blog, support)
- Excludes pages with `noindex` or password-protected
- Caps at 50 primary + 50 optional URLs
- Takes summaries from the page's own text; adds nothing the page does not say

## Why this matters in 2026
The author's figures, as of Q1 2026:
- 10.13% of domains have llms.txt (SE Ranking, 2026)
- Only 0.1% of AI bot traffic actually fetches it
- The author states that Anthropic honors it for ClaudeBot (not checked here)
- Cursor uses it for project understanding
- Standard adoption is growing
- Cost to generate is near-zero

## Inputs
- Base URL, or the site's source folder
- Sitemap URL (optional)
- Output path (default: `./public/llms.txt`; ask if the project has another web root)
- Up to 50 primary and 50 optional pages

## Steps
1. Read `sitemap.xml`. If there is none, start from the home page navigation, or from the site's source files.
2. Open the pages you will list. Skip `noindex` and login-only pages.
3. Sort them with the heuristics above and write the file in the structure above.
4. Show the draft. Write the file only after the user says yes; if one exists, show the difference first.
