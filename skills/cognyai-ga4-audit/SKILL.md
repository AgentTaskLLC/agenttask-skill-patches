---
name: ga4-audit
description: Google Analytics 4 configuration and data-quality audit — key events, data streams, custom dimensions, attribution, retention, PII, Ads link, BigQuery export
version: "1.1.2"
author: Cogny AI
platforms: [google-analytics-4]
user-invocable: true
argument-hint: "[full|config|events|data-quality]"
allowed-tools:
  - Read
  - Write
  - WebFetch
  - WebSearch
---

> Modified by AgentTask on 2026-12-31: the paid Cogny connection and its sign-up were removed; it works from your exports. See AGENTTASK-CHANGES.md.

# GA4 Audit

A one-time audit of a Google Analytics 4 property — configuration *and* data quality.
GA4 collects data the moment the tag fires, but most properties quietly leak trust:
unmarked key events, PII in parameters, no Ads link, `(not set)` traffic. This skill
finds those before they corrupt a quarter of reporting.

## Where the numbers come from

Use whichever the user has, and say in the report which one it was:

- **Exports or screenshots** from Google Analytics 4: the Admin pages named in each step, and Explore tables (free form) downloaded as CSV with the dimensions and metrics named in each step.
- **A read connector for Google Analytics 4 that the user has already set up.** Use it to read only. Do not ask the user to sign up for one.

Ask for the exports once, as one short list, before starting. Run every check the files allow. Mark a check whose data is missing "not checked: needs <export>", and never guess or fill in a number.

Optional and useful for step 5b: visitor totals from a cookieless tool (Plausible, Fathom, Simple Analytics) and order counts from the store, for the same 30 days. They count what GA4 misses, so they turn "data quality" from guesswork into a measured gap.

Companion skills named with a slash (such as `/gtm-audit`) are the author's separate skills: suggest one only if it is installed.

## Usage

`/ga4-audit` — full property audit
`/ga4-audit config` — property + stream + link settings only
`/ga4-audit events` — events, key events, custom dimensions only
`/ga4-audit data-quality` — `(not set)`, PII, anomaly checks only

## Steps

### 1. Property discovery

From Admin → Property details (and Account details if there are several properties, to choose one).

Record: time zone, currency, industry category, and property type.

**Data retention:** ask the user to check Admin → Data collection and modification → Data retention,
and flag it if it's at the 2-month default (it should be 14 months so year-over-year
exploration works). Mark it "unverified" in the report until they confirm.

### 2. Data streams

From Admin → Data streams.

Flag:
- Multiple web streams for one site (splits data, double-counts users)
- Missing iOS/Android streams for a business that has apps
- Enhanced measurement settings: ask the user to open the stream and read them out. Without that, infer what you can from the event list in step 3
  (`scroll`, `file_download`, `view_search_results`, `video_start`, `form_start` present or
  absent), and label it as inferred.

### 3. Key events (conversions)

From Admin → Events (which events are marked as key events), plus one Explore table:

```
Dates: last 30 full days
Dimension: Event name    Metrics: Event count, Key events
```

The report shows which events actually fire and which key events recorded anything. Step 2's
enhanced-measurement inference reads from it.

Flag:
- **No key events configured** — Ads bidding and GA4 reporting both lose their anchor
- Key events marked on noisy automatic events (`page_view`, `scroll`) — inflates the
  conversion count and misleads everyone
- Obvious business goals *not* marked as key events (e.g. `generate_lead`, `purchase`,
  `sign_up`)
- More than ~10–15 key events — when everything is a conversion, nothing is

Fix: the user marks or unmarks the event in GA4 (Admin → Events → toggle "Mark as key
event"). Give them the exact event name, case-sensitive. It takes effect for new data only.
Unmarking also removes the event from any Ads import; say so first.

### 4. Custom dimensions & metrics

From Admin → Custom definitions (the custom dimensions and custom metrics tabs).

Flag:
- Event parameters collected by the tag but **never registered** as custom dimensions
  (the data is invisible in reports). Ask for a Google Tag Manager
  container export (Admin → Export container) and collect the event parameter names the GA4
  event tags send; any parameter with no matching custom dimension is unregistered. Without it,
  ask the user for the tracking plan and say the check is partial
- Approaching the 50 event-scoped / 25 user-scoped dimension limits
- High-cardinality registered dimensions (timestamps, IDs) — they cause `(other)` rows

### 5. Traffic & data-quality report

One Explore table:

```
Dates: last 30 full days
Dimensions: Session default channel group, Session source, Session medium
Metrics: Sessions, Key events, Total users
```

Flag:
- A large `Unassigned` or `(not set)` share — broken UTMs or tagging gaps
  (point the user to `/utm-builder`)
- A `Direct` share above ~40% — usually lost referrer data or missing tags
- Self-referrals (your own domain as a source) — needs an unwanted-referral filter
- Login and payment referrers (`accounts.google.com`, `checkout.stripe.com`, `paypal.com`,
  OAuth providers such as `login.microsoftonline.com`, `github.com/login`, `appleid.apple.com`) —
  they steal credit for the conversion from the real source; add them to the unwanted-referral list
- Internal traffic visible in reports — no internal-traffic filter applied

### 5b. Cross-check against other sources (when the user has them)

Compare the same 30 days:

| Source | Number to ask for | Compare with GA4 | Flag when |
|--------|-------------------|------------------|-----------|
| Plausible, Fathom or Simple Analytics | visitors and visits | total users, sessions | GA4 is >30% lower: consent banner or blockers dropping data |
| Shopify or WooCommerce | order count and total sales | `purchase` event count, total revenue | GA4 purchases <85% of orders, or above 100% (duplicate firing) |

Report each source's number next to GA4's, named. Don't expect a match: cookieless tools
count visitors differently. A gap you can measure goes in the Data quality score; deep
reconciliation belongs in `/conversion-debug`.

### 6. PII & policy check

Scan the event names and custom definitions from steps 3 and 4 for anything that could carry
personal data — `email`, `phone`, `user_email`, full names, raw addresses in
parameters or in the page path / query string.

Then query the URLs themselves; names alone miss PII in query strings. This found real email
addresses and magic-link tokens in a live run:

One Explore table:

```
Dates: last 90 days    Dimension: Page location    Metric: Views    Rows: 50
Filter: Page location matches regex  email=|%40|@|token
```

Ask the user to check this one on screen, or to send only the paths and parameter names,
so personal data isn't copied into the chat.

Any row is a finding. Redact the values when you quote them (show the path and parameter
name, never the address or token).

🔴 PII in GA4 violates Google's policy and risks the property being deleted. Flag it
as critical and name the exact parameter.

### 7. Integrations

From Admin → Product links → Google Ads links.

Flag:
- **No Google Ads link** — conversions can't flow to Ads for bidding (an empty result
  means no link on this property; confirm with the user if they import via another property)
- BigQuery export and Search Console link: ask the user to check Admin → Product links. Recommend BigQuery
  export for any property that wants raw-data analysis (`/ga4-bigquery-schema` covers the
  schema). Mark both "unverified" in the report until confirmed

### 8. Score and report

```
GA4 Audit — [Property Name]
GA4 Health Score: X/100

Score breakdown:
  Configuration ...... X/20   (streams, retention, time zone)
  Key events ......... X/25   (the reporting + bidding anchor)
  Custom dimensions .. X/15
  Data quality ....... X/25   ((not set), Direct, self-referrals)
  Compliance ......... X/15   (PII, internal traffic)

🔴 Critical   — PII collected, no key events, retention at 2 months
🟡 Important  — unregistered dimensions, high (not set), no Ads link
🟢 Optimization — BigQuery export, enhanced measurement tuning

Top 3 Actions:
1. [Highest impact]
2. ...
3. ...
```

### 9. Record findings

```json
{
  "title": "Email address captured in GA4 'page_location' — policy violation",
  "body": "The checkout-success URL includes ?email=… and GA4 stores it in page_location and page_path. Google policy prohibits PII in Analytics and can delete the property. Strip the parameter at the tag, or redact it before the event fires.",
  "action_type": "data_quality",
  "expected_outcome": "PII removed from collection; property compliant",
  "estimated_impact_usd": 0,
  "priority": "critical"
}
```

Action types: `tracking_configuration`, `conversion_setup`, `data_quality`,
`custom_dimension`, `integration`, `compliance`.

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

**When:** after the scored report and the full list of findings have been
delivered and the user has seen them. If only one part was audited
(`config`, `events` or `data-quality`), say so in the note's title. Keep
personal data found in URLs redacted, as in step 6.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the GA4 audit report and for a task about the
   same work. If either exists, show it and offer to update or reuse it.
2. **Ask once, for both, before the first write,** in two or three lines:
   that you can save the GA4 audit report as a note and create one task with
   one subtask for each of the critical and important findings, linked to
   the note; the space and group (`list_spaces`, `list_task_groups`; suggest
   one, let the user pick); and who will be able to see the note. A new note
   is private to the user unless the tool is told otherwise: say so, and
   offer to share it with the space if teammates should read it. The user
   may take one part and drop the other. If they already answered the
   AgentTask question for this job earlier in this session, use that answer
   and don't ask again. If they say no, go on without AgentTask and don't
   ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the GA4 audit report as delivered, and the open
   questions or next steps; write "None" if there are none.
4. **Create the task** (`create_task`, then `create_subtask` for each of the
   critical and important findings, in the order and with the titles used in
   the GA4 audit report), with one sentence on the goal in its description,
   and link the note to it (`link_entities`). When reusing a task, add only
   the subtasks it lacks. If the note is private and the task is not, say
   so: teammates who open the task cannot read the note.
5. **Leave everything open.** Don't assign, start or close anything.
6. **Say what was saved, created and linked,** with codes or links.

Never put secrets, keys or private customer data in a note, task or comment.
This step changes nothing else in this skill: it comes after the skill's own
result and does not replace any file or message the skill asks for. If a
call to AgentTask fails, say so in one line and carry on.

## Critical rules

1. **PII is always critical.** Flag it loudly and name the parameter.
2. **Key events are the anchor** — for GA4 reporting and for Ads bidding. Weight them.
3. **Quote real numbers**: `(not set)` %, dimension counts. Settings nobody has
   checked (retention, enhanced measurement, BigQuery and Search Console links) are "unverified", never guessed.
4. **Read-only.** The user makes every change in GA4; give them the exact place and event name.
5. **Name the source on every cross-check number.** Never average GA4 with Plausible or the store.
