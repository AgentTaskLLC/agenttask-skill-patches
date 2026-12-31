---
name: fix-content
parent: best-aeo-skill
description: Rewrite content for AI citability. Adds expert quotes (+41% citations), inserts statistics (+40% visibility), embeds source attributions (+115% citation likelihood). Idempotent. Use when the user asks to "rewrite", "fix content", "add quotes", "improve citability", or "make my article more citable".
---

> Modified by AgentTask on 2026-12-31: the absent rewrite script replaced by steps the assistant does. See AGENTTASK-CHANGES.md.

# fix-content — sub-skill

Rewrite a page's content to maximize AI citation rates. Based on Princeton KDD 2024 findings.

## When to invoke
- "Rewrite this article for better AI citation"
- "Add quotes and statistics to https://example.com/post"
- "Fix the citability of this page"

## What it does
| Action | Princeton finding |
|--------|------------------|
| Adds expert quotes (2-4 per 1000 words) | +41% citation likelihood |
| Inserts statistics (target 1 per 200 words) | +40% visibility |
| Embeds source attributions (every numeric claim) | +115% citation likelihood |
| Adds ISO-8601 dateModified | 3.2× more citations for content <30 days |

The percentages are the author's claims. Do not repeat them to the user as proven facts.

## Constraints
- Preserves voice (analyzes tone before rewriting)
- Preserves all factual claims (never invents)
- Uses only quotes and statistics that the user supplies or that you found in a source you opened. Give the link for each. If you cannot find one, leave a marked gap and say so; never make up a quote, a number or an expert
- Idempotent (running twice yields same result)
- Skips paragraphs already meeting density targets

## Inputs
- A page URL, a file path or pasted text
- Quote target: up to 4 per 1000 words (default)
- Statistic target: 0.5 per 100 words (default)

## Steps
1. Read the page or file yourself. Note the tone, the claims and the words per section.
2. Mark the paragraphs below the targets and the numbers without a source.
3. Find real sources with web search, or ask the user for theirs. Open each one before citing it.
4. Write the new text and show it next to the old, with the source of every addition.
5. Change a file only after the user says yes, and keep a copy of the original. For a live page, give the user the text to publish.
6. Update `dateModified` only when the content really changed.
