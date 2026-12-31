---
name: fix-schema
parent: best-aeo-skill
description: Generate JSON-LD structured data. Auto-creates FAQPage (highest AI citation surface), Article, Organization, HowTo, Speakable, Product, BreadcrumbList, Person schemas. Reviews required fields before you publish. Use when the user asks for "schema", "structured data", "JSON-LD", "FAQ schema", or "rich results markup".
---

> Modified by AgentTask on 2026-12-31: removed the command for a missing script; the assistant writes the markup and a bundled script checks it. See AGENTTASK-CHANGES.md.

# fix-schema — sub-skill

Generate, validate, and inject JSON-LD structured data for the highest AI citation surfaces.

## When to invoke
- "Add FAQPage schema to /pricing"
- "Generate Article schema for my blog post"
- "Create Organization markup with Wikidata sameAs"
- "Validate my structured data"

## Schemas supported (priority order)
1. **FAQPage** — highest AI citation surface (Rule 36)
2. **Article / BlogPosting / NewsArticle** — required for content pages
3. **Organization** with sameAs to Wikidata/Wikipedia/LinkedIn (Rule 42)
4. **HowTo** — for tutorials
5. **Speakable** — for AI voice surfaces (Google AI Overviews)
6. **Product** + AggregateRating + offers
7. **BreadcrumbList**
8. **Person** (author bios)
9. **VideoObject** + Clip + SeekToAction
10. **LocalBusiness** + GeoCoordinates

Rule numbers refer to [references/structured-data-rules.md](references/structured-data-rules.md).

## Validation
The assistant checks these by reading the markup. `scripts/schema_validate.py` confirms only that each JSON-LD block parses and lists its types.
- Schema.org compliance check
- Google Rich Results structured data eligibility
- Required fields verification
- Cross-schema consistency

## Inputs
- The page: a URL to read, an HTML file, or pasted content
- The schema types wanted (e.g., FAQ, article, organization); suggest them from the priority list if the user does not say
- Whether to only show the blocks (default) or also insert them into the HTML file

## Steps
1. Read the page. Use only facts that are on the page or that the user gives; ask for missing ones (author, dates, prices, ratings, Wikidata link) and never make them up.
2. Write one JSON-LD block per schema type, following the priority list.
3. Show the blocks to the user. Insert them into an HTML file only when the user asks.
4. Check that the saved file parses:
```bash
python3 scripts/schema_validate.py page.html
```
5. Suggest the user runs the published page through the Google Rich Results Test.
