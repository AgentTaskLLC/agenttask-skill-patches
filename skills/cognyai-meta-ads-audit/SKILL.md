---
name: meta-ads-audit
description: Meta Ads audit — audience analysis, creative fatigue, budget pacing, lead quality
version: "1.1.0"
author: Cogny AI
platforms: [meta-ads, tiktok-ads, snapchat-ads, reddit-ads, x-ads]
user-invocable: true
argument-hint: "[full|audiences|creatives|budget]"
allowed-tools:
  - Read
  - Write
  - WebFetch
  - WebSearch
---

> Modified by AgentTask on 2026-12-31: the paid Cogny connection and its sign-up were removed; it works from your exports. See AGENTTASK-CHANGES.md.

# Meta Ads Audit

Comprehensive Meta Ads (Facebook + Instagram) account audit using exports from the ad platform.

## Where the numbers come from

Use whichever the user has, and say in the report which one it was:

- **Exports or screenshots** from Meta Ads Manager: reports for the last 30 days at campaign, ad set and ad level as CSV (with budget, spend, reach, frequency, impressions, clicks, CTR, results and cost per result), a daily spend report for the last 7 days, and screenshots of Audiences and Events Manager.
- **A read connector for Meta Ads Manager that the user has already set up.** Use it to read only. Do not ask the user to sign up for one.

Ask for the exports once, as one short list, before starting. Run every check the files allow. Mark a check whose data is missing "not checked: needs <export>", and never guess or fill in a number.

The same audit (structure, fatigue, audiences, pacing) runs on TikTok, Snapchat, Reddit or X from that platform's own reports; title the report with the platform name. What differs:

- **Frequency** is reported by Meta, TikTok and Reddit. On Snapchat and X, use reach if available, otherwise judge fatigue by CTR decay over time instead.
- **Conversions** use each platform's own pixel and attribution window; don't compare CPL across platforms as if it were the same event.
- Every account has its own currency. With several platforms, report one section per platform side by side and never sum spend or leads across them.

Companion skills named with a slash (such as `/utm-builder`) are the author's separate skills: suggest one only if it is installed.

## Usage

`/meta-ads-audit` — full audit
`/meta-ads-audit audiences` — audience analysis only
`/meta-ads-audit creatives` — creative performance only
`/meta-ads-audit budget` — budget pacing only

## Full Audit Steps

### 1. Account Discovery
If the user has several ad accounts, ask which to audit. Note its name and currency.

### 2. Campaign Overview (last 30 days)
The campaign-level report, active campaigns only.

### 3. Ad Set Analysis
The ad-set-level report, with the age and gender breakdown if available.

Check: audience overlap, frequency saturation, demographic breakdown

### 4. Creative Performance
The ad-level report.

Flag: fatigue (frequency > 3), low CTR, single-creative ad sets

### 5. Audience Health
Screenshots or notes from Audiences (sizes, last updated) and Events Manager (events received, warnings).

Check: audience sizes, stale audiences, pixel health

### 5b. Lead quality (when the user supplies a CRM export)
For B2B lead-gen accounts, Meta's leads say nothing about whether they became pipeline. Match deals from the last 90 days to campaigns by the campaign or UTM fields in the export.
Flag campaigns with cheap CPL but no matched pipeline, and a high share of leads with no UTM values (missing UTMs cap attribution). This is influence, not credit; show it next to Meta's numbers, never added to them.

### 6. Budget Pacing
Compare daily budget vs actual spend for last 7 days. Flag:
- Under-pacing (< 70% of budget)
- Over-pacing (> 110% of budget)
- Budget waste on non-converting campaigns

### 7. Report

```
[Meta / TikTok / Snapchat / Reddit / X] Ads Audit: [Account Name] ([currency])
Health Score: X/100

Account Overview (30d):
Spend: [X] | Reach: [X] | Leads: [X] | CPL: [X]
Influenced pipeline (from the CRM export, if supplied): [X]

Active Campaigns: [N]
Top Performer: [Campaign] — [CPL/ROAS]
Worst Performer: [Campaign] — [why]

Issues Found: [N]
- [Critical] ...
- [High] ...

Top 3 Actions:
1. ...
2. ...
3. ...
```

## Listing findings

Put every finding in the report itself (title, what is wrong and what to do, action type, expected outcome, estimated monthly impact, priority). If the user wants a file, save the same list as a table or CSV in their working folder.
