---
name: seo-rank-tracking
description: "Set up and run rank tracking from ranking exports the user supplies: pick the right keywords to track, segment them by purpose, set baselines, and define alert thresholds. Use this skill when starting a new tracking project, baselining for a campaign, choosing what to monitor, or building a rank reporting cadence. Triggers on rank tracking, keyword tracking, monitor rankings, track positions, what should we track, ranking dashboard, baseline rankings, alert thresholds. Also triggers when a stakeholder wants weekly or monthly ranking visibility."
category: seo-audit-suite
catalog_summary: "Setup, baseline, segmentation, alerting, dashboarding"
display_order: 7
---

> Modified by AgentTask on 2026-12-31: removed the required Ahrefs connection and Rank Tracker setup; it now plans tracking from your exports. See AGENTTASK-CHANGES.md.

# SEO Rank Tracking

Set up and run an ongoing rank tracking program using ranking data the user supplies. Stack-agnostic. Data for this audit comes from files the user pastes or uploads: an export from any SEO tool they already use, plus Search Console and analytics exports. This copy does not connect to an SEO data service. If an export is missing, say so and follow "If required data is unavailable" below. Search Console gives average position for the user's own site; competitor positions need an export from a rank tracker. Produces a tracked keyword set, segmentation, baseline, alert thresholds, and a review cadence.

---

## When to use

- Starting rank tracking for a new property or section
- Baselining before a campaign, content launch, or major site change
- Deciding what keywords are worth tracking
- Setting up a ranking dashboard for stakeholders
- Establishing alert thresholds for ranking drops
- Reviewing whether the current tracked set is still meaningful

## When NOT to use

- Keyword discovery (use `seo-keyword`)
- Competitor keyword analysis (use `seo-keyword-gap-audit`)
- Diagnosing a ranking change that already happened (use `seo-traffic-diagnosis`)
- Single-page audits (use `seo-onpage`)

---

## Required inputs

- Target property
- Target market and language
- Business priorities (which segments matter)
- Existing ranked keywords (Search Console or SEO tool export)
- Stakeholder reporting cadence (weekly, monthly, quarterly)
- The rank tracker the user already has, if any (Search Console exports are enough to start)

---

## The framework: tracking taxonomy

A good tracked keyword set has structure. Random keyword lists produce noisy dashboards. Segmented keyword sets produce signal.

Group every tracked keyword into one of four buckets.

### Bucket 1: Brand keywords

Queries containing the brand name (and major variants and misspellings).

Why track:

- Detect brand visibility issues
- Catch competitors bidding on the brand
- Spot reputation problems early

Volume in this bucket: typically 10-30 keywords for most brands.

Healthy signal: position 1 for all variants. Anything else is investigate-worthy.

### Bucket 2: Money keywords

Queries that drive (or should drive) revenue: high-intent transactional and evaluation-stage queries directly tied to the business model.

Why track:

- These are the keywords that pay the bills
- Movement here directly affects revenue
- Stakeholders care most about these

Volume in this bucket: 30-100 keywords for most properties. More for ecommerce.

Healthy signal: top 3-5 positions. Watch for position drift in either direction.

### Bucket 3: Opportunity keywords

Queries the property is currently ranking on page 2-3 (positions 11-30) with potential to break into top 10.

Why track:

- These are the active growth bets
- Movement reflects whether content investment is working
- Quick wins typically come from this bucket

Volume in this bucket: 50-200 keywords typically.

Healthy signal: trending toward page 1 over a 90-day window.

### Bucket 4: Competitor benchmark keywords

A representative sample of head and torso queries shared with the competitor set, used to track relative position over time.

Why track:

- Measure share of voice
- Spot competitor gains in real time
- Provide industry context for movement

Volume in this bucket: 50-150 keywords.

Healthy signal: relative position improving or holding within a defined competitive band.

---

## Selection criteria

### Brand bucket

- Brand name (exact)
- Brand name + product or service
- Brand name common misspellings
- Brand name + "review", "vs", "alternative"
- Brand-owned product names if relevant

### Money bucket

- Top 20 ranked keywords by traffic value or clicks (from the export)
- Top transactional queries from Search Console with non-trivial impressions
- Conversion-driving queries identified in analytics
- Strategic head terms from `seo-keyword-gap-audit` output

Quality over volume. 50 well-chosen money keywords beats 500 noisy ones.

### Opportunity bucket

- All keywords currently ranking positions 11-30 with monthly volume above a relevance-appropriate threshold
- Queries with rising impression volume in Search Console
- Output from the keyword gap audit's quick wins list

Refresh this bucket quarterly. Opportunity is a moving target.

### Competitor benchmark bucket

- Keywords where 3+ competitors rank in top 20
- Mix of head, torso, and informational queries
- Sized to represent the broader category

This bucket is for relative comparison, not absolute targeting.

---

## Segmentation beyond buckets

Tag every tracked keyword on additional dimensions for filtering:

| Tag | Purpose |
| --- | --- |
| Topic or pillar | Group by editorial theme |
| Funnel stage | TOFU, MOFU, BOFU |
| Content type expected | Article, product page, calculator, etc. |
| Page mapped | Which URL is targeting this query |
| Country and language | For multi-market sites |
| Device | Desktop, mobile |
| SERP feature presence | Featured snippet, AI overview, video, etc. |

Tagging up front pays off when filtering reports later.

---

## Baselines

Capture the starting state on day one.

For each keyword, record:

- Current position
- Current SERP composition (top 10 domains, dominant content type, SERP features present)
- Current click-through rate at that position (from Search Console if available)
- Date of baseline

Baselines are the reference for measuring future movement. Without one, every dashboard is just current state.

---

## Alert thresholds

Not every position change deserves attention. Set thresholds that filter noise.

### Default thresholds

| Bucket | Alert if |
| --- | --- |
| Brand | Position drops below 1 for any tracked variant |
| Money | Position drops by 5+ places, or out of top 10 |
| Opportunity | Position rises into top 10 (positive alert), or drops past 30 |
| Competitor benchmark | Aggregate share-of-voice changes by 10%+ |

Adjust thresholds based on volatility of the niche. High-competition spaces need looser thresholds to reduce false alarms.

### Alert routing

- Brand alerts: notify SEO lead and brand manager immediately
- Money alerts: notify SEO lead within a daily digest
- Opportunity alerts: weekly summary
- Competitor alerts: monthly summary

---

## Workflow

1. **Define scope.** Target property, market, language, stakeholders.
2. **Pull starting data.** Existing ranked keywords, Search Console queries, competitor overlap.
3. **Build the tracked set.** Size each of the 4 buckets to its own volume band. Those bands sum to roughly 140 at every minimum and 480 at every maximum, so a small property landing near 140 is correctly scoped, not under-scoped. Most properties land between 200 and 500.
4. **Segment with tags.** Topic, funnel stage, page mapped, etc.
5. **Prepare tracking.** Give the user the keyword list with tags and locations as a CSV to load into their own rank tracker, or as a tracking sheet to fill from Search Console exports.
6. **Capture baseline.** Day-one positions and SERP composition.
7. **Define alert thresholds.** By bucket. Apply them each time the user brings a new export; the user can also enter them in their own tracker.
8. **Build the dashboard.** See [`references/dashboard-template.md`](references/dashboard-template.md).
9. **Set the cadence.** Weekly review of money + brand. Monthly review of all. Quarterly rebuild of opportunity bucket.
10. **Iterate.** Drop dead keywords. Add new ones. Recalibrate thresholds based on noise.

---

## Failure patterns

- **Tracking too many keywords.** A 5,000-keyword tracker is unreadable. Pick fewer, watch closer.
- **Tracking too few.** A 30-keyword tracker misses the picture. The floor is one populated bucket band per bucket, which is 140 keywords; most properties need 200 to 500.
- **No segmentation.** Untagged tracked keywords produce dashboards that cannot be filtered.
- **No baseline.** Without day-one snapshots, "did the campaign work" becomes unanswerable.
- **Alert fatigue.** Loose thresholds produce too many alerts. Stakeholders stop reading. Tighten.
- **Set and forget.** Tracked keyword sets need quarterly review. Opportunity moves. Money keywords shift.
- **Conflating position with traffic.** A position-1 keyword with no clicks is worse than a position-5 keyword with steady traffic. Layer in CTR and clicks data.
- **Single-device tracking on a mobile-dominant business.** Track the device that matches the audience.
- **Tracking aggregate position only.** Aggregate position averages can hide important movement in specific buckets. Always show by bucket.
- **Reporting absolute position without context.** "We are position 4" means nothing. "Up from position 11 over 60 days" means something.

---

## Output format

A rank tracking setup document with:

1. **Tracking charter.** Property, scope, stakeholders, cadence.
2. **Tracked keyword set.** All keywords with bucket and tag assignments.
3. **Baseline snapshot.** Position, SERP composition, CTR per keyword, or state the gap per the data-availability rule.
4. **Alert configuration.** Thresholds by bucket, routing.
5. **Dashboard layout.** What charts, what filters, what is visible.
6. **Review cadence.** Weekly, monthly, quarterly responsibilities.
7. **Methodology notes.** Country and device settings, refresh frequency, data caveats.

Plus a recurring rank report at the chosen cadence (typically weekly or monthly).

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `create_note` and `update_note`. Tool names may carry a
prefix. If there is no such connector, skip this section silently and work
exactly as the rest of this skill says.

**When:** after the rank tracking setup document has been delivered, or
after a recurring rank report at the agreed cadence. The note holds the
document or report and says where the keyword list is; don't paste hundreds
of keywords into it.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the rank tracking setup or rank report. If
   there is one, offer to update it (`update_note`) instead of making a
   second one.
2. **Ask once, before the first write,** in two or three lines: that you can
   save the rank tracking setup or rank report as a note, its title, the
   space (`list_spaces`; suggest one, let the user pick), and who will be
   able to see it. A new note is private to the user unless the tool is told
   otherwise: say so, and offer to share it with the space if teammates
   should read it. If the user already answered the AgentTask question for
   this job earlier in this session, use that answer and don't ask again. If
   they say no, go on without AgentTask and don't ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the rank tracking setup or rank report as delivered,
   and the open questions or next steps; write "None" if there are none.
4. **Say what was saved,** with its link.

Never put secrets, keys or private customer data in a note, task or comment.
This step changes nothing else in this skill: it comes after the skill's own
result and does not replace any file or message the skill asks for. If a
call to AgentTask fails, say so in one line and carry on.

---

## If required data is unavailable

This skill's output depends on data, measurements, or tool results it cannot generate on its own. When a required input, tool, or data source is unavailable or unverifiable, the sanctioned output is the deliverable with the gap stated: what was needed, what was actually obtained or verified, and which parts of the output are affected. Fabricating, estimating, or interpolating a required number to complete the deliverable is never sanctioned. A stated gap is a complete answer.

---

## Reference files

- [`references/dashboard-template.md`](references/dashboard-template.md) - Template for the rank tracking dashboard layout, including the recurring report structure for weekly and monthly cadences.
