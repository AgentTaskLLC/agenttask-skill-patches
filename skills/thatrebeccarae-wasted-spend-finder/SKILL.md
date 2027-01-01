---
name: wasted-spend-finder
description: "Systematic analysis of Google Ads and Meta advertising spend to identify wasted budget. Produces actionable exclusion lists with thematic categorization and statistical validation. Use when onboarding new accounts, performing monthly hygiene, or preparing for budget optimization."
license: MIT
metadata:
  version: 1.0.0
  category: paid-media
  domain: optimization
  updated: "2026-03-13"
  tested: "2026-03-17"
  tested_with: "Claude Code v2.1"
  origin: custom
  author: Rebecca Rae Barton
  author_url: https://github.com/thatrebeccarae
---

> Modified by AgentTask on 2026-12-31: an optional AgentTask step was added. See AGENTTASK-CHANGES.md.

# Wasted Spend Finder

Identify and categorize wasted ad spend across Google Ads and Meta platforms. Produces uploadable exclusion lists with thematic categorization.

## Install

```bash
git clone https://github.com/thatrebeccarae/claude-marketing.git && cp -r claude-marketing/skills/wasted-spend-finder ~/.claude/skills/
```

## Core Capabilities

### Google Ads Waste Detection

1. **Search Term Waste** — zero-conversion terms above spend threshold
2. **Placement Waste** — Display Network sites/apps and YouTube channels with no conversions
3. **Keyword-Level Waste** — low conversion rate keywords relative to spend

### Meta Ads Waste Detection

1. **Placement Waste** — Audience Network apps, low-quality inventory
2. **Audience Segment Waste** — lookalike/interest targeting with poor performance
3. **Creative Waste** — high frequency + zero conversions, creative fatigue

## Waste Thresholds

### Spend Threshold Formula

```
Waste threshold = Average CPA x Multiplier

Multiplier by campaign type:
- Search (branded): 2x CPA
- Search (non-brand): 3x CPA
- Display: 3x CPA
- Meta (all): 2.5x CPA
```

A search term, placement, or audience segment is flagged as waste when:
- Spend exceeds the threshold AND
- Conversions = 0 AND
- Minimum click threshold is met

### Minimum Click Thresholds

| Campaign Type | Min Clicks Before Flagging |
|---------------|---------------------------|
| Search (branded) | 50 |
| Search (non-brand) | 25 |
| Display / GDN | 15 |
| YouTube | 20 |
| Meta Feed | 20 |
| Meta Stories | 15 |
| Meta Audience Network | 10 |

### Conversion Rate Minimums

Flag keywords/placements performing below these floors:

| Campaign Type | Min Conversion Rate |
|---------------|-------------------|
| Search (branded) | 8% |
| Search (non-brand) | 1.5% |
| Display | 0.3% |
| YouTube | 0.2% |
| Meta Feed | 0.5% |
| Meta Stories | 0.3% |

## Negative Keyword Categorization

Classify wasted search terms into themes for organized exclusion:

| Theme | Pattern | Match Type |
|-------|---------|------------|
| Competitor terms | Brand names, product names | Exact / Phrase |
| Informational intent | how to, what is, tutorial, guide, definition | Phrase |
| Wrong product/service | Related but non-target products | Phrase / Exact |
| Geographic irrelevance | Wrong cities, states, countries | Exact |
| Job/career searches | jobs, salary, hiring, career, resume | Phrase |
| Free/cheap intent | free, cheap, discount, coupon, deal | Phrase |
| Irrelevant modifiers | DIY, homemade, kids, old, used | Phrase |

## Placement Exclusion Categories

### Google Display Network
- Low-quality apps (game apps, utility apps, kids apps)
- Parked domains and MFA (made-for-advertising) sites
- Irrelevant content categories

### YouTube
- Music videos and lyrics channels
- Kids and animation content
- Gaming content (unless relevant)
- Clickbait and low-quality channels

### Meta Audience Network
- Game apps
- Utility and calculator apps
- Foreign language apps
- Apps with under 100 reviews

## Workflow

### 1. Data Collection

Pull data for the analysis period (typically 30-90 days):

**Google Ads:**
- Search terms report
- Placement report (Display + YouTube)
- Keyword performance report
- Campaign/ad group settings for CPA benchmarks

**Meta Ads:**
- Placement breakdown report
- Audience breakdown report
- Ad-level report with frequency data

### 2. Apply Thresholds

Calculate waste threshold per campaign using the formula above. Flag items exceeding thresholds.

### 3. Categorize

Assign each flagged item to a theme category. Group for batch exclusion.

### 4. Generate Exclusion Lists

Output CSV files ready for upload:
- `negative-keywords.csv` — with match type and campaign/ad group scope
- `placement-exclusions.csv` — with reason and spend wasted
- `audience-exclusions.csv` — with segment details and waste amount

### 5. Validate

- Cross-check that exclusions do not remove converting terms
- Verify match types will not over-exclude
- Estimate savings from the proposed exclusions

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `list_task_groups`, `create_task` and `create_subtask`. Tool
names may carry a prefix. If there is no such connector, skip this section
silently and work exactly as the rest of this skill says.

**When:** after step 5 (Validate), once the exclusion lists have been
checked for converting terms and delivered with the estimated savings.
Creating the task is not approval to change a live ad account; the lists
still need human review. Say in the question who will be able to see the
task.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a task that already covers the wasted spend analysis. If there is one,
   show it and offer to reuse it.
2. **Ask once, before the first write,** in two or three lines: that you can
   create one task for the wasted spend analysis with one subtask for each
   of the exclusion lists to review, how many there are, and the space and
   group (`list_spaces`, `list_task_groups`; suggest one, let the user
   pick). If the user already answered the AgentTask question for this job
   earlier in this session, use that answer and don't ask again. If they say
   no, go on without AgentTask and don't ask again.
3. **After their yes, create it** (`create_task`, then `create_subtask` for
   each of the exclusion lists to review, in the order and with the titles
   used in the wasted spend analysis). Put one sentence on the goal in the
   task description, and where the full text is. When reusing a task, add
   only the subtasks it lacks and keep what is already written there.
4. **Leave everything open.** Don't assign, start or close anything: the
   user and their team decide who does what.
5. **Say what was created or reused,** with its code or link.

Never put secrets, keys or private customer data in a note, task or comment.
This skill's results can hold personal, legal or financial details. Leave
names and identifying details out of task and subtask titles, and say so in
your question. This step changes nothing else in this skill: it comes after
the skill's own result and does not replace any file or message the skill
asks for. If a call to AgentTask fails, say so in one line and carry on.

## Safety Rules

1. **Analysis only.** Never make live account changes without human review.
2. **Projections are estimates.** Label all savings projections clearly.
3. **Check for false positives.** Some high-spend zero-conversion terms may be in a consideration window.
4. **Consider attribution.** View-through and assisted conversions may justify some "wasted" spend.
5. **Preserve data.** Export current state before applying any exclusions.

For GAQL query patterns and CSV formats, see [REFERENCE.md](REFERENCE.md).
