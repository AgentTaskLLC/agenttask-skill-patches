---
name: seo-report
description: >
  SEO reporting and analytics dashboard generation. Creates weekly digests,
  monthly performance reports, quarterly strategy reviews, and real-time
  dashboard templates. Use when user says "SEO report", "weekly digest",
  "monthly report", "dashboard", "SEO metrics", "performance summary".
---

> Modified by AgentTask on 2026-12-31: an optional AgentTask step was added. See AGENTTASK-CHANGES.md.

# seo-report — SEO Reporting & Insights

## Report Types

### A. Weekly Digest

Lightweight summary for staying on top of SEO performance.

#### Template Structure
```markdown
# SEO Weekly Digest — [Date Range]

## Quick Stats
| Metric | This Week | Last Week | Change |
|--------|-----------|-----------|--------|
| Organic Sessions | | | ↑/↓ % |
| Avg Position | | | ↑/↓ |
| Keywords in Top 10 | | | +/- |
| New Backlinks | | | +/- |
| Pages Indexed | | | +/- |

## Ranking Changes
### Top 5 Climbers 📈
| Keyword | Was | Now | Change | URL |
### Top 5 Decliners 📉
| Keyword | Was | Now | Change | URL |

## Competitor Activity
- [Competitor A]: [summary of notable changes]
- [Competitor B]: [summary of notable changes]

## New Content Performance
| Title | Published | Indexed | Position | Impressions |

## Technical Issues
- [List any new crawl errors, CWV changes, or security alerts]

## Action Items This Week
1. [ ] [Priority action with assigned owner]
2. [ ] [Second priority action]
3. [ ] [Third priority action]
```

### B. Monthly Report

Comprehensive performance analysis with trends and ROI.

#### Template Structure
```markdown
# SEO Monthly Report — [Month Year]

## Executive Summary
[2-3 sentences on overall performance, key wins, concerns]

## KPI Dashboard
| KPI | Target | Actual | MoM | YoY | Status |
|-----|--------|--------|-----|-----|--------|
| Organic Sessions | | | % | % | 🟢/🟡/🔴 |
| Organic Revenue | | | % | % | 🟢/🟡/🔴 |
| Keywords Top 3 | | | +/- | +/- | 🟢/🟡/🔴 |
| Keywords Top 10 | | | +/- | +/- | 🟢/🟡/🔴 |
| Referring Domains | | | +/- | +/- | 🟢/🟡/🔴 |
| Domain Rating | | | +/- | — | 🟢/🟡/🔴 |
| SEO Health Score | | | +/- | +/- | 🟢/🟡/🔴 |

## Organic Traffic Analysis
- Session trend chart (daily, 30-day)
- Source/device breakdown
- Top landing pages by traffic
- New vs returning user ratio

## Keyword Performance
- Position distribution: #1-3 / #4-10 / #11-20 / #21-50 / #50+
- Striking distance opportunities
- New keyword entries
- Lost keywords

## Content Performance
| Content Piece | Sessions | Avg Position | CTR | Conversions |
- Top 10 performers
- Underperforming content (high impressions, low CTR)
- Content ROI: published this month vs traffic generated

## Backlink Report
- New referring domains acquired
- Lost referring domains
- DR/DA trend
- Notable high-quality links gained

## Competitor Analysis
| Metric | You | Comp A | Comp B | Comp C |
- Share of Voice comparison
- Notable competitor moves

## Technical SEO Health
- CWV status (pass/fail per metric)
- Index coverage trend
- Crawl error summary
- Page speed trends

## Recommendations
### Priority 1 (This Week)
### Priority 2 (This Month)
### Priority 3 (Next Month)
```

### C. Quarterly Strategy Review

High-level strategic assessment for leadership.

#### Template Structure
```markdown
# SEO Quarterly Review — Q[N] [Year]

## Goal Achievement
| Goal | Target | Actual | Status |
| Organic traffic growth | +20% | | |
| Top 10 keywords | 150 | | |
| DR improvement | +5 | | |

## Strategy Effectiveness
- What worked: [strategies that drove results]
- What didn't: [strategies that underperformed]
- External factors: [algorithm updates, market shifts]

## Market Position
- Industry benchmark comparison
- Competitive landscape shifts
- Emerging opportunities

## Investment Summary
| Category | Budget | Spent | ROI |
|----------|--------|-------|-----|
| Content production | | | |
| Link building | | | |
| Technical improvements | | | |
| Tools & platforms | | | |

## Next Quarter Strategy
- Priority initiatives
- Resource requirements
- Expected outcomes
- Risk factors
```

### D. Dashboard Template (Looker Studio)

Real-time SEO dashboard configuration guide.

#### 7 Core Widgets
| Widget | Data Source | Visualization | Refresh |
|--------|-----------|---------------|---------|
| Organic Traffic Trend | GA4 | Line chart (30/90/365 day) | Daily |
| Keyword Position Distribution | GSC | Stacked bar chart | Weekly |
| CWV Status | CrUX | Gauge chart (3 metrics) | Weekly |
| Content Performance | GA4 + GSC | Scatter plot (impressions vs clicks) | Daily |
| Backlink Growth | DataForSEO/Ahrefs | Line chart + area | Weekly |
| Competitor SOV | SERP API | Pie chart | Weekly |
| Alert Counter | Monitoring system | Scorecard (4 severity levels) | Real-time |

#### Data Source Configuration
| Source | Connection | Refresh Rate |
|--------|-----------|-------------|
| Google Search Console | GSC connector (native) | Daily |
| Google Analytics 4 | GA4 connector (native) | Daily |
| CrUX | CrUX BigQuery dataset | Weekly |
| PageSpeed Insights | Custom API connector | On-demand |
| Backlink data | DataForSEO API → Sheets | Weekly |
| SERP data | Bright Data → Sheets | Weekly |

## Data Source Mapping

### Which source for which report section
| Report Section | Primary Source | Secondary Source | Frequency |
|---------------|---------------|-----------------|-----------|
| Traffic overview | GA4 | GSC (impressions) | Daily |
| Keyword positions | GSC | SERP API (validation) | Weekly |
| Content performance | GA4 + GSC (join) | — | Weekly |
| Backlink metrics | DataForSEO | GSC Links Report | Weekly |
| CWV performance | CrUX (field) | PSI (lab) | Weekly |
| Competitor data | SERP API | Bright Data | Weekly |
| Revenue/conversions | GA4 | CRM data | Monthly |

### Cross-Source Reconciliation
When data conflicts:
- **Traffic**: GA4 is source of truth (session-based)
- **Rankings**: GSC is primary (impressions-weighted), SERP API for spot-check
- **CWV**: CrUX field data for ranking (75th percentile), PSI lab for debugging
- **Backlinks**: Cross-validate DataForSEO with GSC Links Report

## Automation Opportunities

### Report Scheduling
| Report | Audience | Delivery | Format |
|--------|---------|----------|--------|
| Weekly digest | SEO team | Monday AM | Markdown/Slack |
| Monthly report | Marketing leadership | 1st of month | PDF/Slides |
| Quarterly review | Executive team | Quarter start | Presentation |
| Alert notifications | SEO team | Real-time | Slack/Email |

### Automated Data Collection
```
Schedule:
  Daily: GSC Search Performance API → rankings DB
  Daily: GA4 Data API → traffic DB
  Weekly: DataForSEO Backlinks → backlinks DB
  Weekly: CrUX API → performance DB
  Weekly: Competitor sitemap diff → changes DB
```

## Report Quality Checklist

- [ ] All metrics have source attribution
- [ ] Period-over-period comparisons included
- [ ] Competitor context provided
- [ ] Actionable recommendations (not just data)
- [ ] Each recommendation has priority and owner
- [ ] Charts have labeled axes and date ranges
- [ ] Executive summary leads with business impact

## Output Format

Generate requested report type with:
1. **Report Header** (type, date range, prepared for)
2. **Executive Summary** (3-5 key takeaways)
3. **Data Tables** (formatted with trends and RAG status)
4. **Visualizations** (described for chart implementation)
5. **Recommendations** (prioritized with impact estimates)
6. **Appendix** (methodology, data sources, definitions)

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `list_task_groups`, `create_note`, `create_task`,
`create_subtask` and `link_entities`. Tool names may carry a prefix. If
there is no such connector, skip this section silently and work exactly as
the rest of this skill says.

**When:** after the requested weekly digest, monthly report or quarterly
review has been delivered with its recommendations and the user has seen it.
If the user only asked for a dashboard template or a reporting schedule,
skip this step.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the SEO report and for a task about the same
   work. If either exists, show it and offer to update or reuse it.
2. **Ask once, for both, before the first write,** in two or three lines:
   that you can save the SEO report as a note and create one task with one
   subtask for each of the recommended actions, linked to the note; the
   space and group (`list_spaces`, `list_task_groups`; suggest one, let the
   user pick); and who will be able to see the note. A new note is private
   to the user unless the tool is told otherwise: say so. The user may take
   one part and drop the other. If they already answered the AgentTask
   question for this job earlier in this session, use that answer and don't
   ask again. If they say no, go on without AgentTask and don't ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the SEO report as delivered, and the open questions or
   next steps; write "None" if there are none.
4. **Create the task** (`create_task`, then `create_subtask` for each of the
   recommended actions, in the order and with the titles used in the SEO
   report), with one sentence on the goal in its description, and link the
   note to it (`link_entities`). When reusing a task, add only the subtasks
   it lacks. If the note is private and the task is not, say so: teammates
   who open the task cannot read the note.
5. **Leave everything open.** Don't assign, start or close anything.
6. **Say what was saved, created and linked,** with codes or links.

Never put secrets, keys or private customer data in a note, task or comment.
This skill's results can hold personal, legal or financial details. Keep the
note private, leave names and identifying details out of task and subtask
titles, and say so in your question. This step changes nothing else in this
skill: it comes after the skill's own result and does not replace any file
or message the skill asks for. If a call to AgentTask fails, say so in one
line and carry on.
