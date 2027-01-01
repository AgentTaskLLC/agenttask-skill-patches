---
name: review-paper
description: Use when writing a literature review article (narrative, scoping PRISMA-ScR or systematic). Scaffolds a 7-part skeleton with a scope and non-overlap statement, summary-table stubs and reporting-guideline wiring, without inventing citations. Original research is /write-paper.
metadata:
  triggers: "review article, scoping review, narrative review, literature review, PRISMA-ScR, write a review"
---

> Modified by AgentTask on 2026-12-31: required companion skills replaced by bundled checks and checklists. See AGENTTASK-CHANGES.md.

# Review-Paper Skill

## Bundled files

PubMed search (free, no account; the search words go to NCBI):

```bash
bash "${CLAUDE_SKILL_DIR}/shared/search-lit/pubmed_eutils.sh" search "<query>" 20 \
  | python3 "${CLAUDE_SKILL_DIR}/shared/search-lit/parse_pubmed.py" esearch
```

That lists PMIDs. For titles and authors, run `fetch_json "<pmid1,pmid2>"` with the same script and pipe
it into `parse_pubmed.py esummary`.

Reference check (free, no account; titles, DOIs and PMIDs of the cited works go to PubMed, CrossRef,
doi.org and OpenAlex; `--offline` sends nothing):

```bash
python3 "${CLAUDE_SKILL_DIR}/shared/verify-refs/verify_refs.py" <refs.bib or manuscript.md> --project-root .
```

It writes `qc/reference_audit.json`.

`${CLAUDE_SKILL_DIR}` means the folder that holds this SKILL.md. Other names written like
`/some-skill` are separate MedSci skills by the same author and are optional. If one is not
installed, say so and let the user choose: add it, have the assistant do that step directly, or skip
it. Never report a check from a missing skill as passed.

The review-article counterpart to `write-paper` (original research). For *reviewing* someone
else's review article, use `/peer-review` or `/self-review` (the RV1-RV9 probes) instead.

## Step 0 — Format + spine axis (the structure-determining choice)

1. Confirm **format** with the user: narrative (SANRA) | scoping (PRISMA-ScR + JBI) |
   systematic (PRISMA 2020). This decides the reporting guideline and the registration path.
2. Choose the **spine axis** — the single most consequential decision: organize the body by
   **modality** (e.g. 2D → 3D), by **task** (generation / QA / deployment), or by
   **lifecycle stage**. Every body section then follows this one axis; mixing axes is the
   most common structural failure.
3. Require a **scope statement + non-overlap boundary** against prior/adjacent reviews — this
   pre-empts the reviewer's first question, "why another review on this?" (user-approval
   checkpoint: confirm the boundary with the user before scaffolding).

## Step 1 — Scaffold the macro skeleton for the format

Load `${CLAUDE_SKILL_DIR}/references/macro_skeleton.md` and write the section for the chosen
format to `manuscript.md` in the manuscript directory, with the summary-table stubs (Step 2) and
that section's figure/table legend plan. The structure depends on the format:

- **Narrative** — the 7-part skeleton below.
- **Scoping / systematic** — IMRaD with one Methods and one Results slot per PRISMA-ScR or
  PRISMA 2020 item (the reference lists them by item number). Do not use the 7-part skeleton
  for these: it has no place for eligibility criteria, search, selection, charting/extraction,
  risk of bias or synthesis methods, nor for study-selection results. The thematic body by
  spine axis goes inside Results → synthesis; frontiers and the evaluation-metrics critique go
  inside Discussion.

The narrative 7-part skeleton:

1. **Abstract** — a 4-5 move version (structured for scoping/systematic).
2. **Introduction** — clinical motivation → technology → **scope + non-overlap block
   (required field, all formats)** → "this review…".
3. **Background / technical principles** — tight; cite once, do not re-survey the field.
4. **Thematic body by spine axis** — each section ends with a **summary table** (stub
   generated to match the type, Step 2).
5. **Frontiers / what is advancing.**
6. **Challenges / discussion** — include an **evaluation-metrics critique subsection** (a
   required quality signal: how the field measures itself, and where those metrics mislead).
7. **Conclusion** — measured. A scoping review maps the evidence; it issues no
   recommendation-grade language or clinical recommendations.

Every citekey must resolve to the project's verified `_src/refs.bib` (built from the user's
library or from bundled PubMed searches, then passed through the bundled reference check). If a claim needs a reference not yet in the library, leave a
`[@NEW:short-topic]` placeholder and look it up with the bundled PubMed search; never fabricate a DOI, author,
year, or citekey.

## Step 2 — Summary-table stub (matched to type)

- Narrative / scoping: `study | year | [spine-axis value] | method | key finding`.
- Systematic: PRISMA flow + a study-characteristics table + an extraction table.

The stub ships with column headers and one placeholder row. Cells (study, year, metric, finding)
are filled only from sources the user supplies or that are verified; an unknown cell stays a
placeholder.

## Step 3 — Reporting + registration wiring

- **Scoping** → PRISMA-ScR (+ JBI charting) + OSF registration.
- **Narrative** → SANRA (a 6-item appraisal aid, not a reporting checklist — do not
  over-enforce it).
- **Systematic** → PRISMA 2020 (+ PROSPERO registration).
- This copy carries the PRISMA 2020 checklist (`shared/check-reporting/PRISMA_2020.md`). For PRISMA-ScR
  use the item numbers in `references/macro_skeleton.md` with the official checklist, and for SANRA track a manual gap table and flag it for the user rather than silently
  skipping the item.

## Step 4 — QC pass

Run these checks on the draft, here or through the author's matching skill when it is installed:

1. Self-review — apply the RV probes in `shared/self-review/narrative_review.md`, or the SC probes in
   `shared/self-review/scoping_review.md` for a scoping review (`/self-review` automates this).
2. Reporting items — go through PRISMA 2020 or PRISMA-ScR item by item (SANRA via the Step 3 manual
   table) and list what is missing (`/check-reporting` automates this).
3. Reference check — every citation resolves; 0 FABRICATED / MISMATCH.
4. Language pass — plain, specific wording (`/humanize`, optional).
5. `/academic-aio` — discoverability pass (optional).

**Convergence gate** — the draft is not done until: self-review fatal = 0; reference check
FABRICATED/MISMATCH = 0; no `[@NEW:...]` placeholder citations remain. The assistant's own review is
not an independent one; say so to the user.

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `list_task_groups`, `create_task` and `create_subtask`. Tool
names may carry a prefix. If there is no such connector, skip this section
silently and work exactly as the rest of this skill says.

**When:** after the Step 4 checks have been run on the draft and the user
has seen what is still missing: self-review problems, missing reporting
items, references that did not resolve and `[@NEW:...]` placeholders. If the
convergence gate is met and nothing is open, skip this step.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a task that already covers the review article QC list. If there is one,
   show it and offer to reuse it.
2. **Ask once, before the first write,** in two or three lines: that you can
   create one task for the review article QC list with one subtask for each
   of the open gaps, how many there are, and the space and group
   (`list_spaces`, `list_task_groups`; suggest one, let the user pick). If
   the user already answered the AgentTask question for this job earlier in
   this session, use that answer and don't ask again. If they say no, go on
   without AgentTask and don't ask again.
3. **After their yes, create it** (`create_task`, then `create_subtask` for
   each of the open gaps, in the order and with the titles used in the
   review article QC list). Put one sentence on the goal in the task
   description, and where the full text is. When reusing a task, add only
   the subtasks it lacks and keep what is already written there.
4. **Leave everything open.** Don't assign, start or close anything: the
   user and their team decide who does what.
5. **Say what was created or reused,** with its code or link.

Never put secrets, keys or private customer data in a note, task or comment.
This step changes nothing else in this skill: it comes after the skill's own
result and does not replace any file or message the skill asks for. If a
call to AgentTask fails, say so in one line and carry on.

## Guards

- Proportionate self-citation; declare an intellectual conflict of interest when an author
  has contributed to the area being reviewed.
- Write only inside the manuscript directory.
