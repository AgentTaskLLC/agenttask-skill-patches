---
name: seo-audit-orchestration
description: "Master orchestrator for a full SEO audit suite, working from SEO data exports the user supplies. Use this skill when running a comprehensive SEO audit, scoping a quarterly health check, doing pre-acquisition SEO due diligence, or post-migration verification. Triggers on full SEO audit, comprehensive SEO review, SEO health check, audit my site, SEO due diligence, audit suite, comprehensive audit, end-to-end SEO. Also triggers when a stakeholder wants the complete picture rather than a single-dimension audit."
category: seo-audit-suite
catalog_summary: "Master orchestrator: sequences the suite, produces a rollup report"
display_order: 1
---

> Modified by AgentTask on 2026-12-31: removed the required Ahrefs connection; it now works from exports you upload. See AGENTTASK-CHANGES.md.

# SEO Audit Orchestration

Run a complete SEO audit by sequencing the sibling audit skills in a defined order. Stack-agnostic. Data for this audit comes from files the user pastes or uploads: an export from any SEO tool they already use, plus Search Console and analytics exports. This copy does not connect to an SEO data service. If an export is missing, say so and follow "If required data is unavailable" below. Produces a single rollup report that synthesizes findings across backlinks, keywords, content, traffic, technical health, and rankings.

---

## When to use

- Running a full SEO audit (quarterly, biannual, annual)
- Pre-acquisition SEO due diligence
- Post-migration verification (after content move, replatform, or domain change)
- Onboarding a new client or new property
- Building a baseline before a major SEO investment
- Diagnosing chronic underperformance

## When NOT to use

- Single-dimension audits (use the specific child skill: `seo-onpage`, `seo-backlink-audit`, etc.)
- Investigating a specific traffic drop (use `seo-traffic-diagnosis`)
- Tactical questions like "which keywords should we target" (use `seo-keyword-gap-audit`)
- Routine monitoring (use `seo-rank-tracking`)

---

## Required inputs

- The site or properties in scope
- Target market and primary languages
- Competitor set (3-5 properties)
- Goal of the audit (baseline, due diligence, fix plan, growth roadmap)
- Time and reporting constraints
- Data exports for the target property (see Phase 2 for the list)

---

## The framework: 6 phases of an end-to-end audit

A complete audit moves through six phases in order. Skipping phases produces gaps. Reordering them produces rework.

### Phase 1: Scope and baseline

Define the audit before running it.

- What is in scope (subdomains, paths, languages)
- What is out of scope
- Goal of the audit (baseline, fix plan, growth roadmap, due diligence)
- Stakeholders and their priorities
- Reporting format and length expectations

Output: a 1-page audit charter.

### Phase 2: Data gather

Ask the user for exports from the SEO tool they use and any companion sources.

Exports to ask for:

- Site overview: organic keywords, organic traffic, top pages, top countries, referring domains, backlinks, anchor text profile
- Site crawl: full crawl results
- Keyword research: target keyword universe and competitor keyword overlap
- Content research: top performing content in target topics
- Rank tracking: current tracked positions if set up

Companion exports:

- Search Console: query and page data, coverage issues
- Analytics: traffic, conversions, segment by source
- Server logs (if available): bot crawl behavior

Document data freshness for every pull. Stale data yields wrong conclusions.

### Phase 3: Run the sub-audits

Run each child audit. Each produces its own findings doc.

| Sub-audit | Skill | What it produces |
| --- | --- | --- |
| Site health | `seo-site-health-audit` | Prioritized technical fix backlog |
| Backlinks | `seo-backlink-audit` | Profile health, toxic list, reclamation list |
| Keywords | `seo-keyword-gap-audit` | Prioritized opportunity list |
| Content | `seo-content-gap-audit` | Create/update/merge roadmap |
| Page-level | `seo-onpage` | Per-page audit on top pages |
| AI search | `seo-aeo-geo` | AI search readiness gaps |

The child skills do the analysis. This skill sequences them and integrates the outputs. If a child skill is not installed, tell the user and run that sub-audit directly, using the "What it produces" column as its scope.

### Phase 4: Synthesize

Combine findings into themes. A list of 200 issues is not an audit. A short list of themes is.

Themes typically emerge in categories like:

- Technical foundation gaps that cap upside
- Content depth gaps in priority topics
- Backlink profile concentration risks
- Keyword opportunities the site is leaving on the table
- Cannibalization or thin coverage
- AI search readiness

Each theme should answer: what is happening, why it matters, what is the size of prize, what is the fix.

### Phase 5: Prioritize

Rank the themes. Use a simple impact/effort matrix.

- Quick wins: high impact, low effort. Do now.
- Strategic plays: high impact, high effort. Plan and resource.
- Maintenance: low impact, low effort. Backlog.
- Avoid: low impact, high effort. Drop.

Tie each theme to a measurable target (organic clicks, ranked keywords in target band, conversions from organic).

### Phase 6: Deliver

Produce the rollup report. See [`references/audit-rollup-template.md`](references/audit-rollup-template.md).

Structure:

- Executive summary (1 page)
- Themes and recommendations (1 page each; count per audit type, from the template's length-targets table)
- Sub-audit findings (linked or appended)
- Roadmap (next 90 days)

Walk stakeholders through it. Get commitment to the next 90 days of work.

---

## Workflow

1. **Charter the audit.** 1-page scope, goal, stakeholders, format.
2. **Confirm the exports.** Check they cover the target property and are recent.
3. **Gather all data.** Work through the export list in phase 2. Document freshness.
4. **Run each sub-audit.** Use the child skills. Each produces its own findings doc.
5. **Synthesize themes.** Hold to the theme count the template's length-targets table gives for this audit type. Each theme ties to an impact and a fix.
6. **Prioritize.** Impact/effort matrix. Quick wins surface to the top.
7. **Draft the rollup.** Use the template. Executive summary first.
8. **Review with the team.** Pressure-test conclusions before stakeholder readout.
9. **Deliver.** Walk stakeholders through. Get commitment to next 90 days.
10. **Schedule the next one.** Audits decay. Rerun on a cadence.

---

## Failure patterns

- **Audit without a goal.** Produces a 60-page document nobody reads. Charter the audit first.
- **All findings, no themes.** A list of 200 issues is data, not an audit. Synthesize into themes.
- **Skipping the sub-audits.** Running one big audit instead of six focused ones produces shallow analysis everywhere.
- **No prioritization.** "Here are 47 things to fix" gets nothing fixed. Rank them.
- **Stale data.** SEO tool indexes update on a delay. Note freshness. Do not draw conclusions from week-old movement.
- **Tool worship.** An SEO tool is one source. Search Console, analytics, and logs add ground truth. Triangulate.
- **Audit-to-audit drift.** Running every audit differently makes trends impossible to spot. Standardize the structure.
- **No 90-day roadmap.** Without a plan after the audit, the audit is shelfware.
- **Solo audit.** Audits done alone miss context. Pull in the people who own the work.

---

## Output format

A rollup audit report with:

1. **Executive summary.**
2. **Audit charter** (scope, goal, methodology).
3. **Themes and recommendations** (each theme with what, why, size of prize, fix).
4. **Sub-audit appendix** (linked outputs from each child skill).
5. **90-day roadmap** (sequenced work with owners and targets).
6. **Methodology notes** (data sources, pull dates, caveats).

Total length, executive summary length, and theme count all vary by audit type: a quarterly health check is not a due-diligence audit. The length-targets table in [`references/audit-rollup-template.md`](references/audit-rollup-template.md) owns those numbers per type. Whatever the type, the executive summary stays readable in 5 minutes.

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `list_task_groups`, `create_note`, `create_task`,
`create_subtask` and `link_entities`. Tool names may carry a prefix. If
there is no such connector, skip this section silently and work exactly as
the rest of this skill says.

**When:** after step 9, once the rollup report has been delivered and the
user has seen it. Offer it once for the rollup, not after each sub-audit:
their findings are in its appendix.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the rollup audit report and for a task about
   the same work. If either exists, show it and offer to update or reuse it.
2. **Ask once, for both, before the first write,** in two or three lines:
   that you can save the rollup audit report as a note and create one task
   with one subtask for each of the 90-day roadmap items, linked to the
   note; the space and group (`list_spaces`, `list_task_groups`; suggest
   one, let the user pick); and who will be able to see the note. A new note
   is private to the user unless the tool is told otherwise: say so, and
   offer to share it with the space if teammates should read it. The user
   may take one part and drop the other. If they already answered the
   AgentTask question for this job earlier in this session, use that answer
   and don't ask again. If they say no, go on without AgentTask and don't
   ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the rollup audit report as delivered, and the open
   questions or next steps; write "None" if there are none.
4. **Create the task** (`create_task`, then `create_subtask` for each of the
   90-day roadmap items, in the order and with the titles used in the rollup
   audit report), with one sentence on the goal in its description, and link
   the note to it (`link_entities`). When reusing a task, add only the
   subtasks it lacks. If the note is private and the task is not, say so:
   teammates who open the task cannot read the note.
5. **Leave everything open.** Don't assign, start or close anything.
6. **Say what was saved, created and linked,** with codes or links.

Never put secrets, keys or private customer data in a note, task or comment.
This step changes nothing else in this skill: it comes after the skill's own
result and does not replace any file or message the skill asks for. If a
call to AgentTask fails, say so in one line and carry on.

---

## If required data is unavailable

This skill's output depends on data, measurements, or tool results it cannot generate on its own. When a required input, tool, or data source is unavailable or unverifiable, the sanctioned output is the deliverable with the gap stated: what was needed, what was actually obtained or verified, and which parts of the output are affected. Fabricating, estimating, or interpolating a required number to complete the deliverable is never sanctioned. A stated gap is a complete answer.

---

## Reference files

- [`references/audit-rollup-template.md`](references/audit-rollup-template.md) - Template for the rollup report including executive summary, theme structure, and roadmap format.
