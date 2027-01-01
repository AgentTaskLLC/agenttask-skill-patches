---
name: client-onboarding-proposal
description: >
  Build a data-backed client onboarding proposal for an agency starting a new engagement, combining an
  SEO + AI-search review with an analysis of the client's current social performance, from exports the
  user supplies. Use this skill whenever an agency wants to show a new (or about-to-sign) client where
  they stand and what the plan is, or says things like "build an onboarding proposal for [client]",
  "we're starting with [client], put together the SEO + social analysis", "create a client proposal with
  audit and social baseline", "scope a SEO + AI + social engagement", or "show the client their
  opportunities and our plan".
---

> Modified by AgentTask on 2026-12-31: removed the SE Ranking and Planable connections; it works from data you supply. See AGENTTASK-CHANGES.md.

# Client onboarding proposal

Produce the document an agency brings to the start of a client relationship: an honest read of where the client stands across SEO, AI search, and social — and a clear, scoped plan for what the agency will do. It pairs search analysis (organic + AI visibility, competitive gaps, site health) with the client's current social performance.

> **Positioning.** This is an **onboarding / early-engagement proposal**, not a cold pitch. It assumes the client can share their own reports. (Without them, the social section can't be produced from data — only what is public on the website and in search.)

## What you need

- **Search data:** an export from Google Search Console, or from whatever SEO tool the agency already uses (keywords with position and volume, competitors, site audit).
- **Social data:** exports or screenshots of each channel's own analytics for the same period.
- The user provides: client domain + brand, market/country (default `us`), and 2–4 competitors. Optionally the engagement goals (e.g. lead gen, brand, local).

Ask for what is missing once. If something cannot be supplied, go on without it and mark it as pending.

## Process

### 1. Scope the proposal
Confirm the client domain, competitors, and what the engagement is meant to achieve. List which reports are available — this decides which sections can carry numbers.

### 2. SEO + AI-search analysis
- **Organic footprint:** traffic, top terms, trajectory. Highlight **striking-distance** terms (high volume, position 11–30) — they're the fastest wins.
- **Competitive gaps:** what competitors capture that the client doesn't (discard junk/off-brand terms). Use the keyword export; without one, compare the public pages and search results by reading them.
- **Site health:** use the supplied audit. Without one, read the main public pages and note titles, descriptions, headings, thin content and broken links. Say how many pages were read; do not give a health score.
- **AI visibility:** ask the user for the answers AI engines give to a few buying questions, and note whether the client or competitors appear.
- **Demand for content:** related questions from the keyword export or from web search — proof there's an audience to win.
- Separate findings into **quick wins** (low effort, near-term) and **strategic plays** (higher effort, compounding).

### 3. Social baseline
From the client's own analytics:
- The connected channels and their audience size.
- **Account-level** reach: followers, total page impressions, and engagement rate. This is the size-of-presence number.
- **Published-content** performance in the window (impressions/engagement *of the posts*). These two impression figures are different scopes (page reach vs post reach) — report them separately and don't add or conflate them.
- Current top posts (what already resonates).
- Current cadence.
- Read it as a baseline: cadence, engagement rate, platform mix, and the obvious gaps.

### 4. Synthesise the proposal
Structure it as: **Where you are** (SEO health + AI visibility + social baseline, with real numbers) → **The opportunity** (competitor gaps, AI gaps, under-used channels, content demand) → **Our plan** (scope across SEO, AI-search optimisation, and social-media management) → **First 90 days** (a concrete, sequenced starter plan) → **How we'll measure it** (the metrics to revisit). Keep claims tied to the data supplied — this is what makes an onboarding proposal land.

### 5. Produce the document
Default to a clean `proposal.md` in the outputs folder. If the user wants a presentation-ready deliverable, build it as a Word document or slides, using a document skill if one is installed.

## Output

A client-ready proposal containing:
1. **Executive summary** — the three or four findings that matter most.
2. **Current state** — SEO health, AI-search visibility, and social baseline, with numbers.
3. **Opportunities** — competitor/keyword/AI gaps and social headroom.
4. **Proposed scope** — SEO + AI + SMM, with how the social workflow runs (planning, approvals, publishing).
5. **First 90 days** and **measurement plan**.

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `create_note` and `update_note`. Tool names may carry a
prefix. If there is no such connector, skip this section silently and work
exactly as the rest of this skill says.

**When:** after step 5, once the proposal has been delivered in the format
the user chose and they have seen it. For a Word document or slides, save
the text only.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the text of the client proposal. If there is
   one, offer to update it (`update_note`) instead of making a second one.
2. **Ask once, before the first write,** in two or three lines: that you can
   save the text of the client proposal as a note, its title, the space
   (`list_spaces`; suggest one, let the user pick), and who will be able to
   see it. A new note is private to the user unless the tool is told
   otherwise: say so, and offer to share it with the space if teammates
   should read it. If the user already answered the AgentTask question for
   this job earlier in this session, use that answer and don't ask again. If
   they say no, go on without AgentTask and don't ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the text of the client proposal as delivered, and the
   open questions or next steps; write "None" if there are none.
4. **Say what was saved,** with its link.

Never put secrets, keys or private customer data in a note, task or comment.
This step changes nothing else in this skill: it comes after the skill's own
result and does not replace any file or message the skill asks for. If a
call to AgentTask fails, say so in one line and carry on.

## Tips

- Be honest about weak spots — a credible baseline (including unflattering numbers) builds more trust than an inflated one, and it makes future wins measurable.
- Tie every recommendation to a finding. "Competitor X ranks for 240 commercial terms you don't" beats "improve your SEO".
- Don't fabricate metrics. If a report is empty or missing a figure, mark it unknown rather than guessing.

## Edge cases & limits

- **Social section needs the client's reports.** If they aren't available yet, produce the search side and clearly mark the social baseline as pending access (frame it as an onboarding step).
- **Missing figures:** some platforms show little page-level data. List those as "data not available" rather than zero, and base totals on the channels that have data.
- **Dates:** state the period and source of every number, and tell the user when a report is more than a month or two old.
- This skill analyses and proposes; it does not create or publish content.
