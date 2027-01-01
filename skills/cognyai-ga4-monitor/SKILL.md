---
name: ga4-monitor
description: Weekly GA4 check — sessions, users, key-event conversions, revenue, channel mix — with week-over-week deltas and tracking-break alerts
version: "1.1.2"
author: Cogny AI
platforms: [google-analytics-4, plausible, fathom-analytics, simple-analytics, adobe-analytics]
user-invocable: true
argument-hint: ""
allowed-tools:
  - Read
  - Write
  - WebFetch
  - WebSearch
---

> Modified by AgentTask on 2026-12-31: the paid Cogny connection and its sign-up were removed; it works from your exports. See AGENTTASK-CHANGES.md.

# GA4 Monitor

A recurring weekly check on a GA4 property. It confirms data is still flowing, reports
traffic and conversions week-over-week, and — most importantly — catches the silent
failure mode: a key event that stopped firing because a tag broke.

Run it once a week. Set up a recurring schedule only if the user asks for one.

## Where the numbers come from

Use whichever the user has, and say in the report which one it was:

- **Exports or screenshots** from Google Analytics 4: the tables named in each step, for this week and the week before, downloaded as CSV from Explore or Reports.
- **A read connector for Google Analytics 4 that the user has already set up.** Use it to read only. Do not ask the user to sign up for one.

Ask for the exports once, as one short list, before starting. Run every check the files allow. Mark a check whose data is missing "not checked: needs <export>", and never guess or fill in a number.

The same checks work on Plausible, Fathom Analytics, Simple Analytics or Adobe Analytics with that tool's own export. With several, run the checks on each and show them side by side, never summed. Store orders or sign-up counts for the same two weeks confirm whether a conversion drop is real or a tracking break (Step 4).

Companion skills named with a slash (such as `/ga4-audit`) are the author's separate skills: suggest one only if it is installed.

## Usage

`/ga4-monitor` — weekly health check of one GA4 property.

For a full one-time review, run `/ga4-audit`. This is the light weekly rhythm.

## Steps

### 1. Read the prior snapshot

Look for `ga4-monitor-latest.md` in the working folder, or ask the user to attach last
week's file. If present, it holds last week's numbers — report every metric as a delta against it. If absent, this is the
first run: report absolutes and note deltas begin next week.

The tables below are GA4. What differs for other providers is noted in each step.

### 2. Data-flow heartbeat

Ask the user to open Reports → Realtime and read out the active users.

If realtime shows zero active users on a site with normal traffic, tagging may be
down. Note it, but confirm against the 7-day report before alarming.

Other providers: use their realtime view, or today's totals if they have none.

### 3. Traffic & engagement (last 7d vs prior 7d)

```
Dates: the last 7 full days (ending yesterday), compared with the 7 days before
Metrics: Sessions, Total users, New users, Engagement rate, Average session duration
```

Pin the windows exactly like this: both are 7 full days and today's partial day is excluded, so
the delta isn't skewed. Use the same two ranges in steps 4 and 5, and the same calendar dates for
other providers. Report each metric with its WoW delta.

| Provider | Numbers to ask for, for each week |
|----------|-----------------------------------|
| Plausible | visitors, visits, bounce rate, visit duration |
| Fathom Analytics | visits, unique visitors, bounce rate, average duration |
| Simple Analytics | pageviews, visitors |
| Adobe Analytics | visits, visitors |

Map "sessions" to visits and "users" to visitors. These tools have no engagement rate;
report bounce rate instead and say so.

### 4. Key-event conversions (the critical check)

The list of key events (Admin → Events), and one table:

```
Dates: the same two weeks as step 3
Dimension: Event name    Metrics: Event count, Key events, Total revenue
```

**Join the table against the key-event list**, not the other way round: a key event with zero events in both
weeks returns no row at all, so start from the key-event list and fill missing rows with 0.
A key event at 0 / 0 is 🟡 "never fires" (a dead or misnamed event; event names are
case-sensitive, so check `/gtm-audit` for a `first_login` vs `FirstLogin` mismatch).

🔴 Alert if any key event recorded conversions last week and **zero this week** — the
tag or GTM trigger has almost certainly broken. This is the single most important
check in the skill.

🟡 Flag key events that dropped >50% WoW without an obvious traffic cause.

Same check on other providers: ask for each goal or event with its count for both weeks. In
those tools "key event" means the goals or events the user named; say so in the output.

**Confirm a drop against the source of truth.** Before calling a drop a tracking break,
compare the same two weeks where the conversion really happens: store orders, or sign-ups in
the user's own database or product analytics. Truth flat + analytics down = 🔴 tracking
break. Both down = a real demand drop; say so and skip the tracking alarm.

### 5. Channel mix

```
Dates: the same two weeks as step 3
Dimension: Session default channel group    Metrics: Sessions, Key events
```

🟡 Alert on:
- A jump in `Unassigned` / `(not set)` sessions — UTMs broke somewhere
- A `Direct` spike — often a tagging or redirect problem
- A channel that fell off a cliff (campaign ended, or tracking lost)

Other providers group by source or referrer rather than GA4's channel groups, so the
`Unassigned` check becomes "a jump in direct / no-referrer visits".

### 6. Output

```
GA4 Monitor — [Property Name] ([Provider])
Week of [YYYY-MM-DD] – [YYYY-MM-DD]

⚠️  Needs attention this week
- [Critical/important first, or "Nothing — data is flowing clean."]

Traffic (7d vs prior 7d)
- Sessions ........ XX,XXX  (+/-X% WoW)
- Users ........... XX,XXX  (+/-X% WoW)
- Engagement rate . XX%     (+/-X pts WoW)

Conversions (7d vs prior 7d)
| Key event | This week | Last week | WoW | Revenue |
|-----------|-----------|-----------|-----|---------|

Channel mix
| Channel | Sessions (WoW) | Conv (WoW) |
|---------|----------------|------------|

Recommended actions
1. ...
```

### 7. Save this week's snapshot

Write this week's metrics (sessions, users, engagement, per-key-event conversions + revenue,
channel mix) to `ga4-monitor-latest.md` in the working folder, and a dated copy to
`ga4-monitor-<YYYY-MM-DD>.md`, so next week can compute deltas. For another provider use its
name in place of `ga4`. If files can't be saved, give the user the block to keep.

### 8. Record findings — selectively

Only list a finding for genuine problems — a key event that stopped, a
channel that collapsed, a `(not set)` spike. A clean week lists nothing.

```json
{
  "title": "GA4 key event 'generate_lead' dropped to 0 this week",
  "body": "'generate_lead' recorded 96 conversions last week and 0 this week while sessions held steady. The form tag or its GTM trigger has broken. Check GTM Preview on the form page and the GA4 DebugView.",
  "action_type": "tracking_break",
  "expected_outcome": "Lead tracking restored; Ads bidding gets signal again",
  "estimated_impact_usd": 0,
  "priority": "critical"
}
```

Action types: `tracking_break`, `data_quality`, `conversion_setup`,
`channel_anomaly`.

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

**When:** after step 8, once the weekly report has been delivered, the
snapshot files are saved and the findings are listed in the report. In a
clean week with no findings, offer only the note. Each week gets its own
dated note, and it does not replace the snapshot files that next week's run
reads.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the weekly GA4 report and for a task about the
   same work. If either exists, show it and offer to update or reuse it.
2. **Ask once, for both, before the first write,** in two or three lines:
   that you can save the weekly GA4 report as a note and create one task
   with one subtask for each of the findings to fix, linked to the note; the
   space and group (`list_spaces`, `list_task_groups`; suggest one, let the
   user pick); and who will be able to see the note. A new note is private
   to the user unless the tool is told otherwise: say so, and offer to share
   it with the space if teammates should read it. The user may take one part
   and drop the other. If they already answered the AgentTask question for
   this job earlier in this session, use that answer and don't ask again. If
   they say no, go on without AgentTask and don't ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the weekly GA4 report as delivered, and the open
   questions or next steps; write "None" if there are none.
4. **Create the task** (`create_task`, then `create_subtask` for each of the
   findings to fix, in the order and with the titles used in the weekly GA4
   report), with one sentence on the goal in its description, and link the
   note to it (`link_entities`). When reusing a task, add only the subtasks
   it lacks. If the note is private and the task is not, say so: teammates
   who open the task cannot read the note.
5. **Leave everything open.** Don't assign, start or close anything.
6. **Say what was saved, created and linked,** with codes or links.

Never put secrets, keys or private customer data in a note, task or comment.
This step changes nothing else in this skill: it comes after the skill's own
result and does not replace any file or message the skill asks for. If a
call to AgentTask fails, say so in one line and carry on.

## Critical rules

1. **Trends over snapshots.** Every metric ships with a WoW delta.
2. **A key event at zero is critical** — it usually means a broken tag, and it
   corrupts Ads bidding too. Check the tag in Google Tag Manager.
3. **Lead with what's broken.** A clean week is one short paragraph.
4. **Read-only.** Surface issues; never change the property.
5. **Name the provider on every number.** Plausible visitors, Fathom uniques and GA4 users
   are counted differently; never add them together.
