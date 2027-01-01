---
name: linkedin-ads-audit
description: Full LinkedIn Ads account audit — campaign structure, targeting, creative performance, spend efficiency
version: "1.1.2"
author: Cogny AI
platforms: [linkedin-ads]
user-invocable: true
argument-hint: ""
allowed-tools:
  - Bash
  - Read
  - Write
  - WebFetch
---

> Modified by AgentTask on 2026-12-31: the paid Cogny connection and its sign-up were removed; it works from your exports. See AGENTTASK-CHANGES.md.

# LinkedIn Ads Audit

Perform a comprehensive LinkedIn Ads account audit using exports from LinkedIn Campaign Manager.

## Usage

`/linkedin-ads-audit` — audit one LinkedIn Ads account

## Where the numbers come from

Use whichever the user has, and say in the report which one it was:

- **Exports or screenshots** from LinkedIn Campaign Manager: the campaign and creative performance reports as CSV (last 30 days, the 30 days before, and 90 days for trends), the demographics report by job title and seniority, and screenshots of each campaign's targeting, budget and conversion settings.
- **A read connector for LinkedIn Campaign Manager that the user has already set up.** Use it to read only. Do not ask the user to sign up for one.

Ask for the exports once, as one short list, before starting. Run every check the files allow. Mark a check whose data is missing "not checked: needs <export>", and never guess or fill in a number.

Optional: a list of target accounts, and a CRM export of deals with company, stage, value and source, for the pipeline checks in steps 4 and 6.

Companion skills named with a slash (such as `/utm-builder`) are the author's separate skills: suggest one only if it is installed.

Report money in the account's own currency. The benchmarks below are USD; convert before scoring, and never add CRM pipeline to LinkedIn-reported conversion value.

## Benchmarks

Use these LinkedIn Ads benchmarks for scoring:

| Metric | Poor | Average | Good |
|--------|------|---------|------|
| CTR | <0.3% | 0.4-0.6% | >0.8% |
| CPC | >$10 | $5-8 | <$4 |
| CPM | >$40 | $25-35 | <$20 |
| Conversion Rate | <1% | 2-4% | >5% |
| Engagement Rate | <0.3% | 0.5-1% | >1.5% |

## Steps

### 1. Choose the ad account

If the user has several ad accounts, ask which to audit. Note its name and currency, and list which exports arrived and which are missing.

### 2. Campaign overview

Get all campaigns (active + recently paused). For each:
- Status, objective, budget type (daily/lifetime)
- Date range and total spend
- Key metrics: impressions, clicks, CTR, CPC, conversions

Flag:
- Campaigns spending >30% of budget with CTR below 0.3%
- Paused campaigns that were performing well (CTR >0.6%)
- Campaigns running >90 days without optimization

### 3. Spend efficiency analysis

Across all active campaigns:
- Total monthly spend vs results
- CPC trend (last 30 vs previous 30 days)
- Cost per conversion by campaign
- Budget utilization (actual spend vs allocated)

Flag:
- Campaigns with CPC >$10 (above LinkedIn average)
- Budget underspend (<70% utilization) or overspend
- Rising CPC trends (>20% increase MoM)

### 4. Targeting review

For each active campaign, analyze:
- Audience size (too narrow <10K or too broad >1M)
- Job title/function targeting specificity
- Industry and company size filters
- Geographic targeting
- Audience expansion settings

Flag:
- Overlapping audiences between campaigns
- Overly broad targeting (no job title/function filters)
- Missing exclusions (existing customers, competitors)

**Who actually saw the ads:** use the demographics report by job title and seniority (impressions, clicks and engagements only). Flag campaigns where >30% of impressions went to titles outside the ICP.

**Target-account coverage (when the user supplies an account list):** match the companies in the demographics report by company to the list, by domain or name. Report % of target accounts reached and engaged. LinkedIn leaves out companies with very few events, so absence isn't proof of no exposure.

### 5. Creative performance

Analyze ad creatives across campaigns:
- Format breakdown (single image, carousel, video, text)
- Per-creative CTR and engagement rate
- Ad copy length and CTA effectiveness
- Creative age (days since launch)

Flag:
- Creatives running >60 days (fatigue risk)
- Single-format campaigns (no A/B testing)
- Low-performing creatives (CTR <0.2%) still active
- Missing formats (no video if budget >$5K/mo)

### 6. Conversion tracking

Check:
- Insight Tag installation status
- Conversion event definitions
- Attribution window settings
- Lead gen form completion rates (if using lead gen)

Flag:
- Missing or misconfigured conversion tracking
- Low form completion rates (<10%)
- No offline conversion import

**Pipeline, not just clicks (when the user supplies a CRM export):** match deals to campaigns by the campaign or UTM fields in the export, for the last 90 days. Report influenced pipeline, won revenue and spend per campaign, and say how the matching was done.

Flag campaigns with top-quartile spend and zero matched deals in 90 days, and campaigns with poor CTR but strong matched pipeline (don't cut those on CTR alone). This is influence, not credit: never sum it across channels or add it to LinkedIn conversion value.

### 7. Budget pacing

For each campaign:
- Daily/monthly spend rate vs target
- Projected end-of-month spend
- Day-of-week performance patterns

Flag:
- Campaigns pacing >20% over or under budget
- Weekend spend on B2B campaigns (usually wasteful)

### 8. Report findings

Present as a scored audit:

```
LinkedIn Ads Audit
Score: X/100

Campaign Structure: X/20
- [PASS/FAIL] Campaign organization
- [PASS/FAIL] Objective alignment
- [PASS/FAIL] Budget allocation

Targeting: X/20
- [PASS/FAIL] Audience specificity
- [PASS/FAIL] Audience overlap
- [PASS/FAIL] Exclusions

Creative: X/20
- [PASS/FAIL] Format diversity
- [PASS/FAIL] Creative freshness
- [PASS/FAIL] A/B testing

Performance: X/20
- [PASS/FAIL] CPC vs benchmark
- [PASS/FAIL] CTR vs benchmark
- [PASS/FAIL] Conversion rate

Tracking & Budget: X/20
- [PASS/FAIL] Conversion tracking
- [PASS/FAIL] Budget pacing
- [PASS/FAIL] Attribution setup
- [PASS/FAIL/N/A] Spend reaches pipeline (needs a CRM export; otherwise N/A)

Top 3 Actions:
1. [Highest impact fix]
2. [Second highest]
3. [Third highest]
```

### 9. Record findings

For EVERY actionable issue found, list it in this form:

```json
{
  "title": "High CPC on 'Decision Makers' campaign ($12.40 vs $5-8 benchmark)",
  "body": "Campaign targeting C-suite titles with single image ads. CPC is 55% above LinkedIn average. Recommend: 1) Test carousel format 2) Narrow to VP+ titles only 3) Add company size >500 filter",
  "action_type": "campaign_optimization",
  "expected_outcome": "Reduce CPC to <$8 within 2 weeks",
  "estimated_impact_usd": 800,
  "priority": "high"
}
```

Action types for LinkedIn Ads:
- `campaign_optimization` — budget, bidding, pacing changes
- `targeting_refinement` — audience, exclusion, geo changes
- `creative_refresh` — new ads, format tests, copy updates
- `conversion_tracking` — pixel, events, attribution fixes
- `audience_management` — overlap, expansion, exclusion updates

## Listing findings

Put every finding in the report itself, with the fields shown above (title, what is wrong and what to do, action type, expected outcome, estimated monthly impact, priority). If the user wants a file, save the same list as a table or CSV in their working folder.

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `list_task_groups`, `create_note`, `create_task`,
`create_subtask` and `link_entities`. Tool names may carry a prefix. If
there is no such connector, skip this section silently and work exactly as
the rest of this skill says.

**When:** after the scored audit and the full list of findings have been
delivered and the user has seen them.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the LinkedIn Ads audit report and for a task
   about the same work. If either exists, show it and offer to update or
   reuse it.
2. **Ask once, for both, before the first write,** in two or three lines:
   that you can save the LinkedIn Ads audit report as a note and create one
   task with one subtask for each of the critical and high-priority
   findings, linked to the note; the space and group (`list_spaces`,
   `list_task_groups`; suggest one, let the user pick); and who will be able
   to see the note. A new note is private to the user unless the tool is
   told otherwise: say so, and offer to share it with the space if teammates
   should read it. The user may take one part and drop the other. If they
   already answered the AgentTask question for this job earlier in this
   session, use that answer and don't ask again. If they say no, go on
   without AgentTask and don't ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the LinkedIn Ads audit report as delivered, and the
   open questions or next steps; write "None" if there are none.
4. **Create the task** (`create_task`, then `create_subtask` for each of the
   critical and high-priority findings, in the order and with the titles
   used in the LinkedIn Ads audit report), with one sentence on the goal in
   its description, and link the note to it (`link_entities`). When reusing
   a task, add only the subtasks it lacks. If the note is private and the
   task is not, say so: teammates who open the task cannot read the note.
5. **Leave everything open.** Don't assign, start or close anything.
6. **Say what was saved, created and linked,** with codes or links.

Never put secrets, keys or private customer data in a note, task or comment.
This step changes nothing else in this skill: it comes after the skill's own
result and does not replace any file or message the skill asks for. If a
call to AgentTask fails, say so in one line and carry on.
