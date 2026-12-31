---
name: grounded-citations
description: Use when inserting a new citation into academic prose, attributing a finding to a source, or summarising what a paper says. Trigger phrases "cite this", "add a citation for X", "what does Smith (2019) say", "summarise this paper", "attribute this finding". Do NOT use for Zotero library housekeeping — use `zotero-operations`. Do NOT use for auditing an existing draft's citations or for verifying that a cited paper actually supports the claim — use `fact-check`.
---

> Modified by AgentTask on 2026-12-31: search-database servers and plugin scripts removed, glossary and tests added. See AGENTTASK-CHANGES.md.

# Grounded citations

> **Glossary:** unfamiliar with **BBT**, **MCP**, **DOI**? See
> [shared/glossary.md](shared/glossary.md) for one-line definitions of
> every acronym this skill uses.

> **Insertion vs verification.** This skill governs *inserting* a
> citation during drafting — it can drop a claim if no source
> supports it. The audit-time counterpart is `verifying-citations`
> (loaded by `fact-check` and by `critic-loop`'s evidence critic),
> which decides whether an *existing* `@citekey` in a manuscript is
> honestly supported by its source. Both demand externalised
> consultation; their *escalation triggers* differ:
> grounded-citations escalates on **recency / context staling**
> (a Zotero child note beats a faded context-window memory);
> verifying-citations escalates on **claim type** (a quoted passage
> or specific β always requires the full text, regardless of how
> the abstract reads). Same goal, different decision axis.

## Bootstrap (first run in this project)

The regression tests this skill uses are in this skill's own folder:
`shared/templates/test_common.py` and `shared/templates/test_citations.py`.
If the project keeps its manuscript in files and has no such tests, offer to
copy both into the project's `scripts/` folder, and copy them only after the
user says yes. Flag that the top of `scripts/test_citations.py` has
project-specific paths they should review. They need Python 3 and nothing
else. For a pasted excerpt, skip this step.

The author's other skills (`critic-loop`, `empirical-integrity`, `systematic-review` and more) are separate and not part of this copy. Where one is mentioned and not installed, carry on without it.

**What it needs.** The user's own Zotero with Better BibTeX, through their Zotero connection (tools named `mcp__zotero__*`). Without that connection, ask the user for a `references.bib` export and the PDFs: the key must come from that file and the consultation from the PDF, and rule 1 becomes "the paper is in the user's export".

## Core rule

Every citation the agent inserts into academic prose must satisfy **all four**
of these requirements. They are conjunctive — failing any one means the
citation may not be made.

1. **In Zotero.** The paper is in the project's Zotero library. If not,
   propose it to the user and, after a yes, add it via `mcp__zotero__zotero_add_item` (`source_type="doi"`, or
   `"url"` when no DOI exists) before the citation is written.
2. **BBT key.** The `[@citekey]` in prose is the Better BibTeX key fetched
   from Zotero via `mcp__zotero__zotero_get_item_metadata` with
   `format="bibtex"`. Never hand-craft keys (`Smith2019`-style); never
   fabricate; never write to Zotero's Extra field to pin a key.
   *Word manuscripts:* the citation is a live Zotero field built from the
   item key instead of a `[@citekey]` — insert it with `word-zotero-track-changes`.
   Requirements 1, 3 and 4 apply unchanged.
3. **Externalised consultation.** At citation time, the paper's content
   is available either as a **fresh MCP response** (abstract, notes, or
   full-text retrieved in the current turn or an adjacent recent turn) or
   as a **Zotero child note** read via `mcp__zotero__zotero_get_notes`.
   Context-window recall alone is **not** sufficient: remembering an
   abstract read 500K tokens ago is not grounding — either re-fetch it
   or read the note. **Operational rule:** if the abstract or fulltext
   was read more than ~5 conversational turns ago, *or* if context has
   been compacted in between, re-fetch via MCP or read the stored
   Zotero note. The boundary is "could the same words still be in your
   working context"; when in doubt, re-fetch.
4. **Claim support.** The consulted content visibly supports the
   attributed claim. If nothing you have consulted supports the claim,
   **drop the claim**. Do not paper over; do not flag for later; do not
   keep a speculative citation. Remove it from prose, or replace the
   attribution with a source that does support the claim.

## What counts as externalised consultation

Ranked by strength:

- **Zotero full-text** via `mcp__zotero__zotero_get_item_fulltext` — the
  paper's own words, strongest grounding.
- **Zotero child notes** via `mcp__zotero__zotero_get_notes` — durable,
  survives context compaction. Preferred when re-citing a paper multiple
  times across a long session.
- **Fresh abstract** via `mcp__zotero__zotero_get_item_metadata`, or from
  the publisher or DOI page opened in this session — minimum acceptable.

**Recommended pattern** for papers cited repeatedly: the first time
the agent reads the paper, write a Zotero child note summarising the
relevant passage (ask once per session before writing notes) via `mcp__zotero__zotero_manage_note` (`action="create"`). That note
becomes the durable consultation artifact for every subsequent citation
— no re-fetch needed, no context-recall gamble.

## Finding a source

Use web search and open the publisher, journal or DOI page yourself. Search
results alone are never a source. If the user has a subscription database
(Scopus, Web of Science), ask them to export or paste the records.

Auditing citations in an existing draft is `fact-check`'s job.

## Regression backstop

`scripts/test_citations.py` (installed by Bootstrap above; source at
`shared/templates/test_citations.py` in this skill's folder) is the recurring
test that catches violations of the rules above: unresolved
`@citekey`s, bare *Author (YYYY)* mentions without a governing `@key`,
and BBT-key uniqueness. Runs in the `critic-loop` test gate alongside
`test_empirical_integrity.py` and (for SR projects)
`test_systematic_review.py`.

**Grow the suite with the project.** When you discover a new citation
failure mode this skill's rule would prevent — a new
reference-manager key format, a new prose pattern that smuggles in
uncited author-year mentions, a DOI-resolution check the project
needs — add the test to `scripts/test_citations.py` before closing
out the task. The failure becomes the sentinel so the same class of
mistake can't silently return.

## Red flags

- You are about to cite a paper that is not yet in Zotero — add it first.
- You are hand-crafting a citation key (`Smith2019`) instead of fetching
  the BBT key from Zotero.
- You are citing from context-window recall when the abstract was read
  many turns ago — re-fetch the abstract or read the Zotero note.
- The consulted content does not actually support the claim and you are
  keeping the claim anyway — **drop the claim**, don't paper over.
- You are citing a paper based only on a title match in a search result,
  without having read its abstract.
- Two sources give conflicting metadata for a paper — resolve before
  citing.
- A DOI search returns no result for a paper you "know" exists — do not
  cite it.
