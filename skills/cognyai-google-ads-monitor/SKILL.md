---
name: google-ads-monitor
description: Weekly Google Ads health check (plus Microsoft Ads, Apple Search Ads and ChatGPT ads when supplied) — budget pacing, spend spikes, disapproved ads, conversion-tracking breaks, CPA/ROAS swings — with week-over-week deltas
version: "1.1.2"
author: Cogny AI
platforms: [google-ads, microsoft-ads, apple-search-ads, openai-ads]
user-invocable: true
argument-hint: ""
allowed-tools:
  - Read
  - Write
  - WebFetch
  - WebSearch
---

> Modified by AgentTask on 2026-12-31: the paid Cogny connection and its sign-up were removed; it works from your exports. See AGENTTASK-CHANGES.md.

# Google Ads Monitor

A recurring weekly check that makes sure your ads are still running smoothly. It
catches the things that break quietly — a disapproved ad, tracking that stopped
firing, a campaign that started overspending — and reports week-over-week so you see
trends, not noise.

Run it once a week. Set up a recurring schedule only if the user asks for one.

## Where the numbers come from

Use whichever the user has, and say in the report which one it was:

- **Exports or screenshots** from Google Ads: report editor tables or campaign views downloaded as CSV, for this week and the week before. The queries in each step list the exact fields needed: use them as the column list for the export. The user can also run them unchanged in a Google Ads script or a read connector.
- **A read connector for Google Ads that the user has already set up.** Use it to read only. Do not ask the user to sign up for one.

Ask for the exports once, as one short list, before starting. Run every check the files allow. Mark a check whose data is missing "not checked: needs <export>", and never guess or fill in a number.

Microsoft Ads, Apple Search Ads and ChatGPT ads work the same way from their own campaign reports. Run steps 2 to 6 for each platform the user supplies and report each in its own block. Never add spend across platforms or currencies.

Companion skills named with a slash (such as `/google-ads-audit`) are the author's separate skills: suggest one only if it is installed.

## Usage

`/google-ads-monitor` — weekly health check of one account.

For a deep one-time review, run `/google-ads-audit` instead. This skill is the light,
repeatable rhythm; the audit is the full teardown.

## Steps

In query results Google Ads money is in micros (divide by 1,000,000); CSV downloads are
already in the account currency. An empty query result (no rows) means zero: no matching rows or no activity in the window. Report
it as 0, not as an error.

### 1. Read the prior snapshot

Look for `google-ads-monitor-latest.md` in the working folder (and `microsoft-ads-`,
`apple-search-ads-` or `openai-ads-monitor-latest.md` for the other platforms), or ask the
user to attach last week's file. If it exists, it holds last week's metrics: every number
this week is reported as a delta against it. If it does not exist, use the prior-week export;
without one, report absolute numbers and note that deltas start next week.

### 2. Account-level performance (last 7d vs prior 7d)

```sql
SELECT metrics.cost_micros, metrics.conversions, metrics.conversions_value,
  metrics.clicks, metrics.impressions
FROM customer
WHERE segments.date DURING LAST_7_DAYS
```

Repeat with a `BETWEEN` range for the prior 7 days. Compute WoW deltas for spend,
conversions, CPA, ROAS, CTR.

**Other platforms, same two 7-day windows:**

| Platform | Report to ask for | Notes |
|----------|-------------------|-------|
| Microsoft Ads | Campaign report | `Spend`, `Conversions`, `Revenue`, `ReturnOnAdSpend`; `Ctr` is a percent |
| Apple Search Ads | Campaign report | Per campaign; taps, installs and cost per install |
| ChatGPT ads | Campaign report with conversions | The end date must be a completed day |

### 3. Per-campaign movement

```sql
SELECT campaign.id, campaign.name, campaign.status, campaign.advertising_channel_type,
  campaign_budget.amount_micros, metrics.cost_micros, metrics.conversions,
  metrics.conversions_value
FROM campaign
WHERE segments.date DURING LAST_7_DAYS AND campaign.status = 'ENABLED'
ORDER BY metrics.cost_micros DESC
```

Prior week, same campaigns (dates are the 7 days before `LAST_7_DAYS`, i.e. 14 to 8 days ago):

```sql
SELECT campaign.id, campaign.name, metrics.cost_micros, metrics.conversions,
  metrics.conversions_value
FROM campaign
WHERE segments.date BETWEEN 'YYYY-MM-DD' AND 'YYYY-MM-DD' AND campaign.status = 'ENABLED'
ORDER BY metrics.cost_micros DESC
```

Join the two on `campaign.id`. A campaign missing from one week had no activity that week (0).

**Delivery gaps** (daily rows for the current week):

```sql
SELECT campaign.name, segments.date, metrics.impressions, metrics.cost_micros
FROM campaign
WHERE segments.date DURING LAST_7_DAYS AND campaign.status = 'ENABLED'
```

Days with zero impressions come back as **missing rows**, not as rows with 0. Compare each
enabled campaign's dates against all 7 days of the window; every absent date is a delivery gap.

🔴 Alert if any campaign:
- Spent >40% more than the prior week
- Dropped to **zero conversions** after converting the week before
- Is capped at its daily budget every day (budget-limited)
- Stopped delivering entirely (zero impressions, still enabled)
- Had delivery gaps: one or more days with zero impressions while enabled (🟡 for a single
  day, 🔴 for two or more, or the most recent days)

Apply the same alerts to the other platforms' campaign rows. Microsoft Ads budget limits
show as `ImpressionLostToBudgetPercent`.

### 4. Ad disapprovals & policy issues

```sql
SELECT ad_group_ad.ad.id, ad_group_ad.policy_summary.approval_status,
  ad_group_ad.policy_summary.review_status, campaign.name, ad_group.name
FROM ad_group_ad
WHERE ad_group_ad.status = 'ENABLED'
  AND campaign.status = 'ENABLED' AND ad_group.status = 'ENABLED'
  AND ad_group_ad.policy_summary.approval_status != 'APPROVED'
```

🔴 Alert on any `DISAPPROVED` ad. 🟡 Flag `APPROVED_LIMITED` (running but throttled).

**Microsoft Ads:** for the top-spending campaigns, flag ads whose editorial status in the ads
export is not approved.

### 5. Conversion-tracking heartbeat

`conversion_action` rejects `metrics.conversions` (PROHIBITED_METRIC_IN_SELECT_OR_WHERE_CLAUSE).
Get per-action volume from `customer`, segmented by action:

```sql
SELECT segments.conversion_action_name, metrics.conversions, metrics.all_conversions
FROM customer
WHERE segments.date DURING LAST_7_DAYS
```

Repeat with the prior week's `BETWEEN` range. An action absent from the result had 0
conversions; an empty result means 0 for every action. To see which actions are primary
(and get a row for each, zeros included), use `all_conversions` on `conversion_action`:

```sql
SELECT conversion_action.name, conversion_action.status,
  conversion_action.primary_for_goal, metrics.all_conversions
FROM conversion_action
WHERE segments.date DURING LAST_7_DAYS
```

🔴 Alert if a primary conversion action recorded conversions last week but **zero**
this week — tracking has almost certainly broken. This is the single most important
check in the skill.

🔴 Also alert if **every primary conversion action is at 0 in both weeks** while GA4 key
events, store orders or Stripe payments are above 0 for the same weeks. That isn't a new
break, so the WoW check above misses it, but Smart Bidding has no signal and every CPA is
meaningless. Ask for the confirmation numbers below even when both Ads weeks are 0.

**Confirm it before alerting.** Ask for the same two weeks from another source: a GA4 table by
event name with event count and key events, store orders, or for SaaS the count of paid
invoices or new subscriptions from the billing system.
Ads conversions at zero while GA4 events or store orders held steady = the Ads tag broke.
Both at zero = the site or checkout broke, which is worse. Microsoft Ads: a campaign whose
`Conversions` went from >0 to 0 with steady clicks gets the same alert (UET tag).

### 6. Budget & bidding drift

```sql
SELECT campaign.name, campaign.bidding_strategy_type,
  campaign.bidding_strategy_system_status,
  campaign.target_cpa.target_cpa_micros, campaign.target_roas.target_roas,
  metrics.cost_micros, metrics.conversions, metrics.conversions_value
FROM campaign
WHERE segments.date DURING LAST_7_DAYS AND campaign.status = 'ENABLED'
```

Flag campaigns whose `bidding_strategy_system_status` is a `LEARNING_*` value (compare with
last week's snapshot to spot a new learning phase), `LIMITED_*` or `MISCONFIGURED_*`, and any
campaign where the target CPA/ROAS is set (non-zero) but actual is >50% off target. Portfolio
strategies keep their targets on `bidding_strategy`, not on the campaign, so a 0 target here
can mean "set at portfolio level".

### 7. Output

```
Google Ads Monitor — [Account Name]
Week of [YYYY-MM-DD] – [YYYY-MM-DD]

⚠️  Needs attention this week
- [Critical/important items first, or "Nothing — account is running clean."]

Performance (7d vs prior 7d)
- Spend ........ $X,XXX  (+/-X% WoW)
- Conversions .. XXX     (+/-X% WoW)
- CPA .......... $XX     (+/-X% WoW)
- ROAS ......... X.Xx    (+/-X% WoW)

Campaign movers
| Campaign | Type | Spend (WoW) | Conv (WoW) | Note |
|----------|------|-------------|------------|------|

Disapproved / limited ads: [N]
Conversion tracking: [OK / BROKEN — details]

Recommended actions
1. ...
2. ...
```

### 8. Save this week's snapshot

Write this week's metrics (spend, conversions, CPA, ROAS, per-campaign figures, disapproval
count) to `google-ads-monitor-latest.md` in the working folder, and a dated copy to
`google-ads-monitor-<YYYY-MM-DD>.md`, so next week can compute deltas. Use the platform's name
for the others. If files can't be saved, give the user the block to keep.

### 9. Record findings — selectively

Only list a finding for genuine problems (disapprovals, tracking breaks,
spend spikes, budget-limited profitable campaigns) — **not** routine numbers. A clean
week should produce zero findings.

```json
{
  "title": "Conversion tracking stopped — 'Lead Form Submit' at 0 this week",
  "body": "'Lead Form Submit' recorded 41 conversions last week, 0 this week, while clicks held steady. The tag or GTM trigger has likely broken. Check the GA4/Ads conversion tag.",
  "action_type": "conversion_tracking",
  "expected_outcome": "Tracking restored; Smart Bidding gets accurate signal again",
  "estimated_impact_usd": 0,
  "priority": "critical"
}
```

Action types: `conversion_tracking`, `budget_adjustment`, `campaign_optimization`,
`policy_fix`, `bidding_strategy`.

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

**When:** after step 9, once the weekly report has been delivered, the
snapshot files are saved and the findings are listed in the report. In a
clean week with no findings, offer only the note. Each week gets its own
dated note, and it does not replace the snapshot files that next week's run
reads.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the weekly ads report and for a task about the
   same work. If either exists, show it and offer to update or reuse it.
2. **Ask once, for both, before the first write,** in two or three lines:
   that you can save the weekly ads report as a note and create one task
   with one subtask for each of the findings to fix, linked to the note; the
   space and group (`list_spaces`, `list_task_groups`; suggest one, let the
   user pick); and who will be able to see the note. A new note is private
   to the user unless the tool is told otherwise: say so. The user may take
   one part and drop the other. If they already answered the AgentTask
   question for this job earlier in this session, use that answer and don't
   ask again. If they say no, go on without AgentTask and don't ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the weekly ads report as delivered, and the open
   questions or next steps; write "None" if there are none.
4. **Create the task** (`create_task`, then `create_subtask` for each of the
   findings to fix, in the order and with the titles used in the weekly ads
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

## Critical rules

1. **Trends over snapshots.** Always report WoW deltas. A single week's number is
   noise.
2. **Lead with what's broken.** If nothing is wrong, say so in one line and keep the
   report short.
3. **Tracking break = critical, always.** It corrupts every downstream number.
4. **Read-only.** Never pause campaigns or change budgets — surface, don't act.
5. **One block per platform, each in its own currency.** No blended totals.
