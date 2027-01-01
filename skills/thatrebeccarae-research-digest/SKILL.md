---
name: research-digest
description: "Generate structured research briefs from RSS feeds and web sources on any topic. Synthesizes multiple sources into actionable analysis with key findings, data points, expert perspectives, and content angles."
license: MIT
metadata:
  version: 1.0.0
  category: strategy
  domain: research
  updated: "2026-03-13"
  tested: "2026-03-17"
  tested_with: "Claude Code v2.1"
  origin: custom
  author: Rebecca Rae Barton
  author_url: https://github.com/thatrebeccarae
---

> Modified by AgentTask on 2026-12-31: an optional AgentTask step was added. See AGENTTASK-CHANGES.md.

# Research Digest

Generate structured research briefs from RSS feeds, web sources, and industry publications.

## Install

```bash
git clone https://github.com/thatrebeccarae/claude-marketing.git && cp -r claude-marketing/skills/research-digest ~/.claude/skills/
```

## Core Capabilities

- Pull from RSS feeds, web search, and curated sources
- Assess source credibility and recency
- Cross-reference findings across multiple sources
- Extract trends, data points, and expert opinions
- Identify counter-arguments and nuance
- Produce actionable research briefs

## Workflow

### 1. Source Collection

Gather raw material from:
- **RSS feeds** — industry blogs, news sites, newsletters (via any RSS reader/API)
- **Web search** — targeted queries for recent coverage
- **Industry reports** — analyst reports, whitepapers, earnings calls
- **Social/community** — Reddit, Twitter/X, LinkedIn discussions

### 2. Source Assessment

Evaluate each source on:

| Criterion | Weight | Scale |
|-----------|--------|-------|
| Credibility | 30% | Original research > analysis > aggregation > opinion |
| Recency | 25% | Last 7 days > 30 days > 90 days > older |
| Relevance | 25% | Directly on topic > adjacent > tangential |
| Uniqueness | 20% | Novel data > unique angle > common knowledge |

### 3. Synthesis

- Identify convergent themes (3+ sources saying the same thing)
- Flag divergent views (contradictions between sources)
- Extract specific data points with citations
- Note the "so what" — why this matters for the target audience

### 4. Brief Generation

Produce a structured markdown brief.

## Brief Structure

```markdown
# Research Brief: [Topic]
**Date:** YYYY-MM-DD
**Depth:** Quick scan / Standard / Deep dive
**Sources reviewed:** [count]

## Executive Summary
- [Key finding 1]
- [Key finding 2]
- [Key finding 3]

## Key Findings

### Finding 1: [Headline]
[2-3 paragraph analysis with source citations]

### Finding 2: [Headline]
[2-3 paragraph analysis with source citations]

## Data Points
| Metric | Value | Source | Date |
|--------|-------|--------|------|

## Expert Perspectives
- "[Quote]" — [Name, Title, Source]

## Counter-Arguments & Nuance
- [Opposing view with source]

## Content Angles
- [Angle 1: how to use this research in content]
- [Angle 2]

## Sources
1. [Source name] — [URL] — [Credibility: High/Medium/Low]
```

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `create_note` and `update_note`. Tool names may carry a
prefix. If there is no such connector, skip this section silently and work
exactly as the rest of this skill says.

**When:** after step 4 (Brief Generation), once the finished brief or report
with its sources has been delivered and the user has seen it. Skip it when
the user asked for `raw-notes` output only.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the research brief. If there is one, offer to
   update it (`update_note`) instead of making a second one.
2. **Ask once, before the first write,** in two or three lines: that you can
   save the research brief as a note, its title, the space (`list_spaces`;
   suggest one, let the user pick), and who will be able to see it. A new
   note is private to the user unless the tool is told otherwise: say so,
   and offer to share it with the space if teammates should read it. If the
   user already answered the AgentTask question for this job earlier in this
   session, use that answer and don't ask again. If they say no, go on
   without AgentTask and don't ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the research brief as delivered, and the open
   questions or next steps; write "None" if there are none.
4. **Say what was saved,** with its link.

Never put secrets, keys or private customer data in a note, task or comment.
This step changes nothing else in this skill: it comes after the skill's own
result and does not replace any file or message the skill asks for. If a
call to AgentTask fails, say so in one line and carry on.

## Options

| Option | Values | Default |
|--------|--------|---------|
| Time range | 24h, 7d, 30d, 90d | 7d |
| Depth | quick, standard, deep | standard |
| Focus | topic keyword or category | required |
| Output | brief, report, raw-notes | brief |

## Quality Standards

1. **Minimum 3 independent sources** per key finding
2. **Recency bias** toward last 30 days unless historical context is needed
3. **Always include counter-arguments** — at least one contrarian or skeptical view
4. **Separate facts from opinions** — clearly label which is which
5. **Link to original sources** — never cite without attribution
6. **No speculation** — if data is missing, say so rather than guessing

For source credibility framework and synthesis methodology, see [REFERENCE.md](REFERENCE.md).
