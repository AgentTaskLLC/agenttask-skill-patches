---
name: systematic-review
description: Use when running a full systematic literature review (SLR) — PRISMA-style search, screening, coding, and export. Trigger phrases "systematic review", "SLR", "PRISMA", "screen papers", "code papers", "full-text screening". Do NOT use for isolated Zotero enrichment — use `zotero-operations`; for PDF retrieval alone — use `retrieving-pdfs`. Targets social sciences; medical-SLR instruments (RoB 2, ROBINS-I, PRISMA-P) are out of scope.
---

> Modified by AgentTask on 2026-12-31: outside language-model screening, API keys and the plugin pipeline removed. See AGENTTASK-CHANGES.md.

# systematic-review

A social-science systematic review, run with the user step by step. You
search open sources, read the user's database exports, screen, code and
write the logs yourself. Nothing is sent to another language model or a
screening service, and no API key is needed.

## What it needs

- **Search results.** The user runs the approved queries in the databases
  they have access to and uploads the exports (CSV, RIS or BibTeX). You can
  add open sources through web search. Never present your own web search as a
  complete database search: record it as "other sources".
- **Full texts.** PDFs the user uploads or has in Zotero, or open-access pages
  you open.
- **Zotero (optional).** With the user's Zotero connection, decisions can
  also be written as tags. Without it, the CSV logs are the record.

Say early what is realistic: you read every abstract and paper in this
session, so agree batches (for example 50 abstracts or 5 papers at a time)
and report after each. For thousands of records, tell the user that this
takes many sessions; the logs make it possible to resume.

## Stages

```
scope brief → search strings → exports from the databases → merge and dedup →
title/abstract screening → get PDFs → full-text screening and coding →
QA with evaluators → human adjudication → final table and PRISMA counts
```

Principles:

- **One record of decisions.** `screening/records.csv` holds one row per
  unique paper with an `id`. `screening/abstract_screening.csv` and
  `screening/fulltext_screening.csv` are append-only: one row per decision,
  with id, decision, code, reason, protocol version and date. The last row per
  id is the current decision. If the user works in Zotero, the tags are the
  record and the CSV is the history; agree this at the start.
- **Fix the data, don't work around it.** When records miss a DOI, ISSN or
  abstract, pause and show them. Do not add silent title-match fallbacks
  until the user confirms the data cannot be fixed.
- **Resumable stages.** At the start of a session read the logs and skip what
  is already decided.
- **Never delete a record.** Exclude it with a code.
- **Walk the user through the process.** At every milestone say where you are,
  what you will do, what the user must do, what is finished and what remains.
  Assume the user knows systematic reviews, not this tooling.

## Scope lock-in (required before any search)

Before running ANY search — **including piloting and volume probes** —
the scope brief must exist at `systematic-review/scope.md` in the project
AND the user must have explicitly confirmed it in the current session
("proceed", "looks good", "confirmed", or equivalent). Silence is not
confirmation, and "experiment with X" is not confirmation of the
surrounding scope.

The gate exists because "just a pilot search" shapes the methods:
keyword combinations get baked into the user's mental model, volume
numbers anchor downstream inclusion calls, and reframing after a
pilot is more expensive than reframing on paper. Pin down scope on
paper, get explicit sign-off, then search.

**Brief contents (every section required before asking for
confirmation):**

1. **Focal construct / phenomenon scope** — what is the central
   topic, and at what breadth? Give the breadth as a narrow / medium
   / broad choice with a concrete definition of each, and justify
   the choice. (E.g. a review on "remote work" could go narrow
   = post-2020 pandemic-induced remote work, medium = any scheduled
   telework since 2000, broad = all spatially distributed work
   arrangements.)
2. **Population / unit of analysis / context** — what units are in
   scope (individuals / teams / firms / ventures / SMEs / industries
   / countries / etc.)? Geographic / sectoral / temporal-era
   restrictions? If multiple units appear in the scope, name the
   synthesis strategy (separate strands? single framework?).
3. **Research question(s)** — one or more focal questions the review
   will answer. If the synthesis will map multiple streams of the
   literature — e.g. X-as-antecedent vs X-as-outcome, or phenomenon
   used as a tool vs studied as a domain vs applied as a research
   method — name the streams. Flag whether streams are a narrative
   device only, or whether a per-paper `research_stream` coding
   field should be added to the coding schema
   (this is a proposal, not a prescription).
4. **Time window** — start year (inclusive), end year (inclusive),
   and the reason for the start year (a pivot paper, a technology
   event, a round number with a defence).
5. **Journal set** — tier list (AJG/ABS 2024 / FT50 / ABDC), which
   field codes within it, and whether the search is filtered by ISSN.
6. **Database access** — which databases the formal search will use. Ask
   which ones the user can export from (for example Web of Science or
   Scopus through their university), and offer the open ones they can
   search in a browser (OpenAlex, Semantic Scholar, PubMed, ERIC). For a
   formal SR, two or three databases are typical. Record the chosen set
   and any available-but-excluded databases, with the user's reason.
7. **Exclusion criteria** — language restriction? editorials / book
   reviews / proceedings? conference papers? predatory-listed
   journals?
8. **Search keyword blocks** — the literal term lists for each
   Boolean block of the query (typically one block per scope
   dimension identified in items 1–2). These lists go verbatim into
   Scopus / WoS / OpenAlex queries. Present them block-by-block,
   with wildcards where stemming is needed (WoS does not stem
   phrases; Scopus does), and ask the user to approve each block.
   Do not run a query without explicit approval,
   because small term choices (e.g. `"firm growth"` alone vs
   `"firm growth" OR "venture growth" OR "business growth*"`)
   drastically change recall.

Draft the brief in conversation, ask the user to confirm, then write
`systematic-review/scope.md`.

If the user changes scope mid-run, update `scope.md` first, get fresh
confirmation of the changed blocks, then search again. Never silently
expand keyword coverage.

**Self-check before every search:** has `scope.md` been written? Has the
user said "proceed" (or equivalent) since the brief was finalised? If either
answer is no, STOP and finish the interview.

## Tag prefix (only when decisions go to Zotero)

Agree this before writing any tag. Every tag that records *this review's*
judgement is namespaced: `agentic-ai/abstract:include`, not a bare
`abstract:include`. Two reasons: typing the prefix in Zotero's tag selector
shows just this review, and two reviews in one library cannot overwrite each
other's decisions.

Propose a short default from the focal construct (`ai-agents-teams`,
`growth-aspirations`): 1-32 characters, lowercase letters, digits and interior
hyphens. Show the tags it will produce, get a yes, and record the prefix in
`scope.md`. Changing it later orphans every tag already written.

| Tag | Meaning |
|---|---|
| `<prefix>/abstract:include`, `:exclude`, `:borderline` | Decision at title-abstract stage. One per item |
| `<prefix>/fulltext:include`, `:exclude`, `:unavailable` | Decision at full-text stage. One per item |
| `<prefix>/search:<query-label>` | Which query found it |
| `<prefix>/<field>:<value>` | Optional: a coded value from a closed list |
| `<prefix>/qa-flag`, `/qa-hard`, `/qa-soft-include`, `/qa-soft-exclude`, `/qa-wrong-code` | An evaluator flagged it. Removed after adjudication |
| `<prefix>/qa-adjudicated-include`, `/qa-adjudicated-exclude` | The human's final decision. Permanent |
| `predatory:flag`, `retracted:flag`, `doctype:*` | Facts about the paper, so not prefixed. Warnings, not exclusions |

Coded fields go in a child note titled `SLR Coding: <prefix>` on each include.
Show the first few tag changes and get a yes before writing in bulk.

## Search

**Pilot before the formal run.** After the scope is confirmed, have the user
try a few keyword combinations and report the hit counts. Adjust the blocks
with them, update `scope.md`, then fix the strings.

**Write the exact query for each database**, ready to paste, from the approved
blocks. Record for each: database, string, fields searched, filters, date, hit
count and export file name, in `screening/search_log.md`. These go into the
methods section.

**Source preference.** Degrade gracefully when a subscription is missing:

| Preference | Source | Notes |
|---|---|---|
| 1 | Web of Science | Strong field coverage for social sciences; can filter by ISSN |
| 2 | Scopus | Strong alternative; similar journals |
| 3 | OpenAlex | Free and open; weaker precision for niche topics |
| 4 | Semantic Scholar | Free; good for recent work and citations; returns no ISSN, so weak for a journal-restricted search |

A formal SR typically combines two or three. A user without WoS or Scopus can
still run a defensible SR with open sources, provided the coverage gaps are
disclosed in the methods section. Do not use Crossref as a search source: it
has no Boolean query language. It is good for looking up metadata by DOI.

**Citation search (forward snowballing) — a second stream.** When the object of
the review is a specific named work — a method, a scale, a framework, a
dataset — a paper that applies it often uses none of the topic words. What it
does contain is a citation. State the seed papers in the protocol before
running. Ask the user to export "cited by" lists for the seeds, decide with
them whether the journal list applies to this stream, and report it as "other
sources". A record found by both streams counts as a database hit.

**The databases do not search the same fields, and it can dominate
recall.** OpenAlex's `search=` covers **full text**. Scopus
`TITLE-ABS-KEY` and WoS `TS=` cover **title, abstract and keywords
only**. Every mixed run has always inherited that asymmetry silently.

It is not a footnote. Measured across six management journals, 2011+:

| phrase | title+abstract | full text | ratio |
|---|---|---|---|
| "job satisfaction" (topic) | 160 | 415 | 2.6x |
| "moderated mediation" (topic) | 95 | 271 | 2.9x |
| "three-way interaction" (method) | 17 | 113 | 6.6x |
| "common method bias" (method) | 1 | 181 | 181x |

Papers advertise their **topic** in the abstract and bury their
**method** in the Methods section. So when the review's target population
is defined by something the paper *did* rather than what it is *about* —
a specific estimator, a scale, a design, a robustness check — an
abstract-limited search has a hard recall ceiling, and no amount of term
tuning reaches past it because the words are not in the indexed fields.
One review measured 16.2% recall against its own ground truth of
three-way-interaction papers; the field split above predicts 15%.

Three consequences for protocol design:

- **Ask early whether your inclusion criterion is topical or
  methodological.** If methodological, expect Scopus and WoS to
  under-retrieve, plan for OpenAlex to carry recall, and say so in the
  limitations rather than discovering it in a recall check.
- **Report the fields searched for each database.** PRISMA requires it.

**Technical tips:**

- **Wildcard multi-word phrases for WoS.** Scopus stems phrases; WoS does not.
  Write `TS=("growth aspir*" OR ...)`.
- **Merge abstracts during dedup.** Same DOI from two databases: keep the
  record with the non-empty abstract.
- **Second-pass dedup by title and first author**, because one database may
  lack the DOI. Never merge two records whose DOIs differ.
- **Keep the numbers**: records per database, duplicates removed, records
  removed before screening. You need them for PRISMA.

Merge the exports with a short local script when Python is available, or by
hand for small sets, and show the user the counts and the doubtful pairs.

**Missing abstracts.** Look on the publisher or DOI page. Do not use text that
is a fragment of the body. An item without an abstract is borderline, never
excluded.

**Records that are not articles.** Label supplements, front matter
("Editorial Board", "Issue Information") and retraction notices, skip them in
screening, and report them as "records removed before screening".

**Predatory journals.** Check journals against Beall's archive
(<https://beallslist.net/>) or an equivalent list. A hit is a warning for the
author, never an exclusion.

## Screening protocol (required before the first decision)

The protocol lives in `screening/protocol.md` and is **the** record of what got
in and what got out at stage 1. PRISMA expects it to be fixed before screening
starts, not tuned while decisions accumulate. It contains:

- **Research question**, verbatim from the scope brief.
- **Inclusion criteria** (population, construct, outcome): decision rules that
  can be applied to a title and abstract. Each has an **examples** list (what
  passes) and a **NOT relevant** list (common false positives).
- **Exclusion codes E1 to E5**: one per missing criterion plus a catch-all, 40
  characters or fewer.
- **Bias line.** Default: be liberal; missing a relevant paper costs more than
  reading one extra full text. Change it only with a defensible reason.
- **Version**, for example `v1-YYYY-MM-DD`. It goes into every log row.

Draft it in conversation, show it in full, and have the user approve it
criterion by criterion. Then do a pilot of about 20 records together, compare
your decisions with theirs, and fix the wording before the rest.

**During screening:**

- Decide `include`, `exclude` (with a code) or `borderline`, from the title and
  abstract alone, with a one-line reason. Never from memory of the paper.
- Uncertain or no abstract: `borderline`, which goes on to full text.
- If a criterion changes, bump the version, get a fresh yes, and re-screen the
  records it affects. Keep the old rows.

## Coding protocol (required before the first full text)

Add a coding schema to `screening/protocol.md`. Fields added after coding starts
create inconsistent columns, so fix it first.

1. Start from `key_findings`, `sample`, `method`. Propose additions from the
   research questions: `theories_and_references`, `direction_of_relationship`,
   `moderators_boundary_conditions`, `causal_inference_strength`,
   `future_research`, `research_stream`. 5-15 fields is typical. Each has a
   name, a description and an example.
2. Decide which fields have a closed list of values. Only those can become
   Zotero tags; forty values is noise, five is useful.
3. Write the stage-2 criteria (what the full text must show that the abstract
   could not) and the exclusion codes FE1 to FE5.
4. Have the user approve it field by field, and bump the version.

**During coding:** read the full paper, not the abstract. For every coded value
note the page or section it comes from. Write "not reported" when the paper does
not say; never infer a number. Work in small batches, and write each paper to the
log before opening the next. When one field changes later, re-code only that
field and keep the user's own edits in the others.

A paper whose full text cannot be obtained is `unavailable`, not excluded on
content. Try the publisher page, an open-access copy and the user's library
first, and list what is missing for the user.

## Post-screening QA

After full-text coding, and after every re-run, launch three evaluators and then
a **human adjudication** loop on whatever they flag.

#### The three evaluators

Launch them as three parallel subagents, each with a fresh context. Without
subagents, do the three passes one after another, re-reading the sources.
Every evaluator flags items; **no evaluator ever re-decides**.

- **Inclusion validator.** Input: every row decided `include`, with
  the recorded reason and the key coding fields. Prompt asks it to
  flag **false positives** — papers that slipped through despite
  failing one of the inclusion criteria. Each flag marks severity
  **HARD** (clearly fails a named criterion) or **SOFT** (borderline,
  defensible). Returns a bulleted list, one per flagged item, with
  `item_key`, severity, and a one-sentence reason.
- **Exclusion validator.** Input: a **stratified sample** across
  exclusion codes — 6–8 items per code. Rationale: each exclusion
  code is a potential source of systematic false negatives, so
  sample across codes rather than uniformly across all exclusions.
  The prompt asks the agent to flag items the screener excluded that
  *should* have been included (false negatives) — HARD if clearly so,
  SOFT if borderline. Also flags a separate category `WRONG_CODE`:
  the exclusion stands but the code is wrong (e.g. exclusion E3 when
  the real reason is E1).
- **Coding-quality validator.** Input: a **random sample** of ≈20 %
  of included papers with **every coding field shown in full** (not
  truncated). The prompt checks each field for: bare labels (should
  be prose), missing citations where theories are named, fabrication
  risk (a claim that sounds too specific to have come from the
  paper), inconsistency across fields, and thin/vague entries. Ends
  with a single-word ship-it verdict and per-paper notes.

The 20 % threshold for coding-quality spot-checks is the author's
default. Smaller corpora (< 40 includes) warrant 100 % review;
larger corpora (> 200 includes) can drop to 10 % with a quality
audit built in.

Each evaluator returns the item id, a verdict, the severity and the reason. Record
the flags in `screening/qa_flags.csv` (and as `qa-*` tags when Zotero is used).

#### Human adjudication loop

Show the user each flagged paper with the decision, the reason, the coding fields
and the flag. **The user decides**: keep, flip, or correct the code. Then:

1. Append the final decision to `screening/fulltext_screening.csv`; with Zotero,
   replace the stage tag and the `qa-*` tag in one step.
2. Write one line to `screening/qa_review.md`.

Never settle a flag yourself.

#### `screening/qa_review.md` structure

A single markdown file in the project's `screening/` directory with
two sections.

**Scope clarifications.** Protocol-level decisions the adjudicator
made while working through flags. These apply **going forward** and
propagate back into the screening prompt version for any future
re-run. Format:

> 1. **\<one-line rule\>** — \<paragraph rationale\>. *(YYYY-MM-DD)*

Example: *"Cross-country GEM studies at country-year level are in
scope. Rationale: the GEM cluster is a coherent strand; fragmenting
it weakens synthesis."*

**Adjudication log.** One line per flagged item, in processing order.
Format:

> `{item_key}` **{short citation}** — **{kept DECISION / flipped to
> DECISION [EXCLUSION_CODE]}** — \<one-to-two-sentence rationale\>.
> *(YYYY-MM-DD)*

Group related flips onto one line when the rationale is identical
(e.g. "10 GEM studies — all kept INCLUDE — see scope clarification
1"). Individual contentious flips get their own line.

This file **is** the methods-section evidence for the manuscript's
QA paragraph. Without it, the adjudication is not reproducible.

#### Red flag

You are about to silently drop a flagged item. Never. Every flagged item gets one
line in `qa_review.md`, even if the decision is "kept without change".

## Retraction check

Before the final table, look up each included DOI on the publisher page for a
retraction notice, or ask the user to run the list through a retraction database.
Flag a hit; the user decides whether to keep it with a note, replace it or drop it.

## Results and data integrity

- Export the includes with every coded field to `screening/coded_papers.csv`.
- **PRISMA arithmetic.** `include + borderline + exclude = total screened`;
  `coded include + exclude + unavailable = total at full text`. Compute the counts
  from the logs, never by hand, and stop when they do not add up.
- Draw the PRISMA flow diagram (Mermaid or SVG) from those counts.
- Every number, date, query and version in the manuscript comes from the logs.
- In the methods section, say that an AI assistant did the first screening and
  coding, which model, and how the human check was done.

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `create_note` and `update_note`. Tool names may carry a
prefix. If there is no such connector, skip this section silently and work
exactly as the rest of this skill says.

**When:** at the very end of the review, once the flagged papers are
adjudicated, the retraction check is done, `screening/coded_papers.csv` is
exported and the PRISMA counts add up. Not at earlier milestones or between
batches. The CSV logs stay the record of decisions.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the PRISMA counts and the QA review log. If
   there is one, offer to update it (`update_note`) instead of making a
   second one.
2. **Ask once, before the first write,** in two or three lines: that you can
   save the PRISMA counts and the QA review log as a note, its title, the
   space (`list_spaces`; suggest one, let the user pick), and who will be
   able to see it. A new note is private to the user unless the tool is told
   otherwise: say so, and offer to share it with the space if teammates
   should read it. If the user already answered the AgentTask question for
   this job earlier in this session, use that answer and don't ask again. If
   they say no, go on without AgentTask and don't ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the PRISMA counts and the QA review log as delivered,
   and the open questions or next steps; write "None" if there are none.
4. **Say what was saved,** with its link.

Never put secrets, keys or private customer data in a note, task or comment.
This step changes nothing else in this skill: it comes after the skill's own
result and does not replace any file or message the skill asks for. If a
call to AgentTask fails, say so in one line and carry on.

## Scope note

This skill targets **social-sciences systematic reviews** (management,
entrepreneurship, IS, organizational behavior). Medical / clinical SLR
instruments — evidence hierarchies (I–VII), RoB 2, ROBINS-I, PRISMA-P
preregistration — are **out of scope** for v0.1. A medical-SLR variant
would need those plugged in; forcing them into social-science reviews
is domain-inappropriate.

## Red flags

- You are about to search, screen or code before the user approved the scope or
  the protocol.
- You are deciding from what you remember about a paper instead of its text.
- A count in the manuscript was typed by hand.
- You are matching records without a DOI by title without showing them first.
- A paper from a flagged journal is being excluded silently.
- You are about to call a web search a systematic database search.
- You are asked for an API key. This copy needs none.
