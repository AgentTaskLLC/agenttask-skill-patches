---
name: seo-ai-social-report
description: "Generate one unified performance report that brings together SEO rankings, AI-search visibility and social engagement from exports the user uploads, delivered as a short text summary in chat plus a self-contained interactive HTML report. Use this skill whenever the user wants a combined cross-channel report, or says things like \"give me a full report across SEO and social\", \"how did we do this month across search and social\", \"combined SEO + AI + social report for [client]\", \"build a cross-channel dashboard\", or \"one report that covers rankings, AI visibility and social\"."
---

> Modified by AgentTask on 2026-12-31: SE Ranking and Planable calls removed. See AGENTTASK-CHANGES.md.

# Unified SEO + AI + social report

Most reporting forces clients to read three tools separately. This produces one view: search rankings, AI-search visibility and social engagement from the exports you have, with quick text conclusions for the inbox and an interactive HTML report for the detail.

## Prerequisites

- **Search data:** an export of rankings or organic traffic by month (any SEO tool, or Search Console).
- **AI-search data (optional):** an export from a visibility tool, or counts from AI answers the user collected.
- **Social data:** exports from each network's own analytics, or from the scheduler the user already uses.
- The user provides: domain + brand, market/country (default `us`), the reporting period (default: previous calendar month), and optionally competitors for share-of-voice.
- If a source is missing, leave its section out and say so. Do not fill gaps with estimates.

## Process

### 1. Scope
Confirm domain, period, competitors, and which exports are available. Resolve the period to explicit start/end dates.

### 2. Read the SEO export
- Ranking trend: average position and visibility by month, if present.
- Organic traffic by month for the chosen country.
- Site-health number, only if the user supplies one from a crawl.

### 3. Read the AI-search export
- Brand presence, link presence, average position, plus monthly trend if the export has more than one date. If there is no earlier period, treat the figures as a baseline and do not show growth.
- Share of voice vs competitors, only if competitor figures were supplied.

### 4. Read the social exports
- **Account-level** audience, impressions and engagement rate.
- **Published-post** totals in the window. (Different scope from account impressions: keep them separate.)
- Top 5 posts, and number of posts published in the period.
- For a monthly social trend, use one bucket per month.

### 5. Write the quick conclusions (chat)
A ~10–15 line plain-text summary: the headline move in each of the three areas (SEO, AI search, social), then 2–3 specific callouts ("what moved", "what to watch"). This is the part most people actually read — make it sharp and number-led, no filler.

### 6. Build the interactive HTML report
Write one self-contained HTML file: a card/section layout with inline SVG charts, including a **dual-axis** trend chart. Populate it with the **real data** from the exports:

- **KPI cards:** organic traffic, AI presence / share of voice, social impressions, engagement rate, posts — each with a real period-over-period change where you have one (leave the delta blank otherwise; never invent it).
- **Trend charts (interactive):** ranking/organic trend, AI presence trend, social impressions & engagement. **When two series have very different scales** (e.g. organic traffic in the thousands vs AI opportunity traffic in the hundreds, or impressions vs engagement), plot them on a **dual axis** or in separate charts — don't squash them onto one axis or the smaller line flatlines.
- **Share of voice:** a bar chart of brand vs competitors (omit if no competitors).
- **Top posts** and **What moved / What to watch** — same callouts as the text summary.

Inline the data as JavaScript arrays in the file (no external data files, no `localStorage`). Save to the outputs folder as `{client}-{period}-cross-channel-report.html`, then share the file with the user. Read the inline script through once for syntax errors before presenting.

## Output

1. **Quick conclusions** — short text summary in chat (the numbers + 2–3 callouts).
2. **Interactive HTML report** — self-contained file with KPI cards, hoverable trend charts, share-of-voice, and top posts.

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `create_note` and `update_note`. Tool names may carry a
prefix. If there is no such connector, skip this section silently and work
exactly as the rest of this skill says.

**When:** after the quick conclusions have been given in chat and the HTML
report file has been shared with the user. The note holds the text summary,
the reporting period and where the HTML file is, not the HTML itself.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the cross-channel report summary. If there is
   one, offer to update it (`update_note`) instead of making a second one.
2. **Ask once, before the first write,** in two or three lines: that you can
   save the cross-channel report summary as a note, its title, the space
   (`list_spaces`; suggest one, let the user pick), and who will be able to
   see it. A new note is private to the user unless the tool is told
   otherwise: say so, and offer to share it with the space if teammates
   should read it. If the user already answered the AgentTask question for
   this job earlier in this session, use that answer and don't ask again. If
   they say no, go on without AgentTask and don't ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the cross-channel report summary as delivered, and the
   open questions or next steps; write "None" if there are none.
4. **Say what was saved,** with its link.

Never put secrets, keys or private customer data in a note, task or comment.
This step changes nothing else in this skill: it comes after the skill's own
result and does not replace any file or message the skill asks for. If a
call to AgentTask fails, say so in one line and carry on.

## Tips

- Keep the chat summary tight; the HTML is the detailed artefact. Don't duplicate the full report in chat.
- Label data sources in the report footer (the name of each export and its date) and stamp the generation date and exact date range.
- Round for readability (48K, 4.2%); never fabricate a trend. If a series has one data point, show the point and skip the trend line.
- Mark partial periods (e.g. a month-to-date bucket) clearly so a short bar isn't read as a drop.

## Edge cases & limits

- **No GA4 / no Looker Studio.** This report covers what the uploaded exports contain: search/AI visibility and social engagement, not cross-channel conversion attribution. State this in the footer.
- **Limited page-level social analytics:** some networks do not export page-level metrics. Base totals on the channels supplied and note the rest as "data not available".
- **Thin periods:** if little was published or rankings barely moved, say so plainly rather than dramatising noise.
- **No competitors provided:** skip the share-of-voice section instead of leaving an empty chart.
