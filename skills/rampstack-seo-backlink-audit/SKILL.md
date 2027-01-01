---
name: seo-backlink-audit
description: "Audit a backlink profile using backlink exports the user supplies: profile health, anchor text distribution, toxic link identification, lost link reclamation, and gap analysis against competitors. Use this skill when reviewing backlink health, scoping a disavow project, recovering from a manual action, planning link building, or doing M&A due diligence on a property's link equity. Triggers on backlink audit, link profile, toxic links, disavow, anchor text analysis, lost links, link reclamation, referring domains, link gap. Also triggers when traffic decline correlates with link loss or when an unnatural link warning appears in Search Console."
category: seo-audit-suite
catalog_summary: "Profile health, anchor mix, toxic links, reclamation, gap analysis"
display_order: 2
---

> Modified by AgentTask on 2026-12-31: removed the required Ahrefs connection; it now works from backlink exports you upload. See AGENTTASK-CHANGES.md.

# SEO Backlink Audit

Audit a backlink profile using backlink data the user supplies. Stack-agnostic. Data for this audit comes from files the user pastes or uploads: an export from any SEO tool they already use, plus Search Console and analytics exports. This copy does not connect to an SEO data service. If an export is missing, say so and follow "If required data is unavailable" below. The Search Console links report covers the user's own site only; competitor links need an export from another tool. Produces a profile health assessment, a toxic link list (if needed), a reclamation list, and a gap analysis against competitors.

---

## When to use

- Periodic backlink health check (quarterly or biannual)
- Recovering from a Google manual action or unnatural link warning
- Scoping a disavow file
- Pre-acquisition due diligence on link equity
- Planning a link building campaign (need a baseline)
- Investigating ranking drops correlated with link loss
- Recovering lost links after a migration or replatform

## When NOT to use

- Building new links (use `seo-offpage`)
- General SEO audits (use `seo-audit-orchestration`)
- Keyword opportunity analysis (use `seo-keyword-gap-audit`)
- Technical issues unrelated to links (use `seo-site-health-audit`)

---

## Required inputs

- Target property (root domain, subdomain, or URL prefix)
- Competitor set (3-5 properties with comparable strategies)
- Time window (typically last 12-24 months)
- Backlink exports for the property and, for the gap analysis, for the competitors
- Search Console manual action status (if any)
- Recent SEO history (migrations, link campaigns, penalties)

---

## The framework: 5 dimensions of a backlink profile

A profile is healthy when all five dimensions are healthy. Issues in any one can cap rankings or invite penalties.

### Dimension 1: Referring domain quality

Volume of links matters less than the quality and relevance of the linking domains.

Read from the backlink export:

- Total referring domains (current and trended)
- Domain Rating distribution (DR bands)
- Topical relevance of linking domains
- Geographic distribution (where appropriate)
- Domain age and trust signals

Healthy signal: a long tail of relevant, established domains. Concentration in any single source is a risk.

### Dimension 2: Link velocity

How fast links are gained or lost.

Read from the backlink export:

- New referring domains per month (trended 12-24 months)
- Lost referring domains per month
- Net change

Healthy signal: steady positive growth. Sudden spikes suggest paid campaigns or negative SEO. Sudden drops correlate with redirect mistakes, content removal, or the linking sites going down.

### Dimension 3: Anchor text distribution

The mix of anchor types tells search engines what the property is about and whether the profile looks natural.

Categories to map:

- Branded (the brand name)
- Naked URL
- Generic ("click here", "this page")
- Exact-match keyword
- Partial-match keyword
- Image (alt text or none)

Healthy signal: branded and naked URL anchors dominate. Exact-match keyword anchors are a small minority. Heavy exact-match concentration triggers spam filters.

### Dimension 4: Link types

Not all links are equal.

Categories:

- Dofollow versus nofollow
- Editorial versus directory or comment
- In-content versus footer or sidebar
- Sponsored or UGC tagged
- Redirect chains
- Lost links recoverable via outreach

Healthy signal: editorial in-content dofollow links from relevant sites dominate.

### Dimension 5: Competitive gap

What links do peers have that you do not?

Read from the backlink export:

- Domains linking to 2+ competitors but not the target
- Domains linking to 1 competitor with high relevance to the target
- Top performing competitor pages by referring domain count

Healthy signal: the gap is shrinking over time. A widening gap is a strategic risk.

---

## Workflow

1. **Charter the audit.** Goal, scope, time window, competitor set.
2. **Collect baseline data from the exports.** Referring domains, anchor text, link types, lost links, competitor overlap.
3. **Map the profile across 5 dimensions.** One section per dimension.
4. **Identify red flags.** Velocity spikes, anchor concentration, low-DR concentration, suspect TLDs, repeated footprints.
5. **Build the toxic list (if needed).** Use the criteria in [`references/toxic-link-criteria.md`](references/toxic-link-criteria.md).
6. **Build the reclamation list.** Lost links worth recovering via outreach.
7. **Build the gap list.** Domains linking to peers, prioritized by relevance.
8. **Synthesize.** Profile health verdict, top 3 risks, top 3 opportunities.
9. **Recommend.** Disavow (rare), reclamation outreach, link building targets, monitoring cadence.
10. **Document and hand off.** Outputs feed `seo-offpage` and `seo-audit-orchestration`.

---

## Failure patterns

- **Disavow happy.** Most profiles do not need a disavow. Disavowing legitimate links damages rankings. Use it only after a manual action or clear algorithmic signals.
- **Counting links instead of evaluating them.** A profile with 10,000 referring domains can be weaker than one with 200 high-quality editorial links.
- **Ignoring lost links.** Recovering a lost link is faster and cheaper than building a new one.
- **No competitor benchmark.** Profile health is relative. A "low" backlink count for a tier-1 competitor is a "great" count for a niche site.
- **Anchor text panic.** A high exact-match percentage in absolute terms is fine for niche sites where the brand and keyword overlap. Investigate before disavowing.
- **One-time audit.** Profile health drifts. Audit on a cadence (quarterly minimum for active properties).
- **Treating one tool as ground truth.** Any backlink tool sees most links but not all. Triangulate with Search Console for completeness.
- **Over-indexing on Domain Rating.** DR is a relative metric, not a quality signal. A DR-30 niche site can be more valuable than a DR-80 generalist.

---

## Output format

A backlink audit document with:

1. **Executive summary.** Profile health verdict and top risks.
2. **Profile snapshot.** Key metrics: referring domains, DR distribution, anchor mix, velocity, or state the gap per the data-availability rule.
3. **5-dimension analysis.** One section per dimension with findings.
4. **Toxic link list.** If needed. Disavow file ready format.
5. **Reclamation list.** Lost links worth recovering, with contact paths.
6. **Gap list.** Top 50 domains linking to competitors but not target.
7. **Recommendations.** Disavow (Y/N), reclamation outreach plan, link building targets.
8. **Methodology.** Data sources, pull dates, criteria used.

Length: 8-15 pages depending on profile complexity.

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `list_task_groups`, `create_note`, `create_task`,
`create_subtask` and `link_entities`. Tool names may carry a prefix. If
there is no such connector, skip this section silently and work exactly as
the rest of this skill says.

**When:** after step 9, once the backlink audit document has been delivered
and the user has seen its recommendations. A saved disavow recommendation is
a proposal, not approval to submit a disavow file.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the backlink audit document and for a task
   about the same work. If either exists, show it and offer to update or
   reuse it.
2. **Ask once, for both, before the first write,** in two or three lines:
   that you can save the backlink audit document as a note and create one
   task with one subtask for each of the recommendations, linked to the
   note; the space and group (`list_spaces`, `list_task_groups`; suggest
   one, let the user pick); and who will be able to see the note. A new note
   is private to the user unless the tool is told otherwise: say so, and
   offer to share it with the space if teammates should read it. The user
   may take one part and drop the other. If they already answered the
   AgentTask question for this job earlier in this session, use that answer
   and don't ask again. If they say no, go on without AgentTask and don't
   ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the backlink audit document as delivered, and the open
   questions or next steps; write "None" if there are none.
4. **Create the task** (`create_task`, then `create_subtask` for each of the
   recommendations, in the order and with the titles used in the backlink
   audit document), with one sentence on the goal in its description, and
   link the note to it (`link_entities`). When reusing a task, add only the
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

- [`references/toxic-link-criteria.md`](references/toxic-link-criteria.md) - Decision framework for classifying a link as toxic, including the disavow file format and threshold guidance.
