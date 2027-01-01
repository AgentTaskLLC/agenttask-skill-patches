---
name: define-variables
description: Use when exposure, outcome, covariate or eligibility definitions and cutoffs need a citable basis before the protocol. Reads the data dictionary first, then maps each variable to a guideline or published definition and the database columns in a citation-backed table.
metadata:
  triggers: "variable definition, phenotype definition, operationalization, cutoff justification, inclusion criteria, case definition, grouping criteria, literature-grounded definition, canonical definition, 변수 정의, 정의 근거"
---

> Modified by AgentTask on 2026-12-31: links to two companion skills replaced by bundled PubMed search and reference-check scripts. See AGENTTASK-CHANGES.md.

# Define-Variables Skill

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

Map each exposure, outcome, covariate, and eligibility variable to a canonical guideline/consensus
definition, cross-check it against prior operationalizations in comparable cohorts, then map it to
the available DB variables. Call after `/design-study` (and any literature search), before
`/write-protocol`.

## Inputs

1. **Research question** (one sentence)
2. **Candidate variables** — exposure, outcome, key covariates, eligibility filters
3. **Data dictionary path** (xlsx / csv / markdown) OR explicit list of available DB columns
4. **Cohort type** (e.g., health-screening, NHANES-like, claims, registry) — informs which prior-art cohort to compare against

Missing inputs → ask once, then proceed.

## 4-Tier Pipeline (DB codebook + token-efficient literature)

### Tier 0 — DB codebook lookup (mandatory for DB-backed observational studies)

**Trigger**: project has a `project.yaml::db.dictionary_path` field pointing to a machine-readable codebook (xlsx/csv/markdown), OR the user supplied a dictionary path in inputs. If neither, skip to Tier 1.

For every candidate DB variable — **before** touching literature — open the dictionary and record, verbatim, the sheet name, row number, and code→meaning mapping. This prevents the most common observational-study error: assuming a column code (`status == 0`, `grade == 4`) means what it intuitively reads like, when the codebook says otherwise.

Per variable:

1. Locate the variable in the dictionary by exact column name.
2. Copy verbatim: the sheet title, row number, and full code→meaning mapping (or unit/range statement for continuous vars).
3. Paste into the `Dict. sheet & row` + `Dict. verbatim` columns of the operationalization table.
4. If the variable is not found, OR the codebook is silent on a specific code value, file a question to the DB owner / data steward. Do NOT infer from cross-tabs, do NOT guess, do NOT proceed with that variable until a verbatim answer exists.

Empirical checks (value distributions, cross-tabs with related columns) are useful for sanity testing **after** the verbatim codebook meaning is recorded — never as a substitute for it.

Recommend committing a `DICTIONARY_FIRST_POLICY.md` at the project root (or shared-config path) with the canonical dictionary path and the escalation contact.

**Exit gate**: before Tier 1, cross-check every row's `Dict. sheet & row` and `Dict. verbatim` against the source dictionary; no DB-backed row may be left blank.

### Tier 1 — Canonical index lookup (no API calls)

Look the variable up in `references/common_definitions.md` (hepatology, metabolic/endocrine, renal, pulmonary, cardiovascular, oncology/imaging incidentalomas, alcohol exposure). On a hit, record the guideline, year, canonical cutoff, and BibTeX key. Done — no PubMed search.

### Tier 2 — Targeted PubMed search (focused queries only)

For variables NOT in Tier 1, OR when subgroup justification is needed (Asian-specific cutoff, pediatric, young-adult, pregnancy, etc.), run the bundled PubMed search with **one query per variable** — never a general sweep, which buries the signal. Query pattern:

```
"{construct} definition {cohort type} {subgroup qualifier}"
e.g., "obstructive sleep apnea prevalence Korean health screening cohort"
```

Stop searching a variable once the first 1-2 papers converge on the same definition. If more than five variables need Tier 2, list them and confirm with the user before running the rest.

### Tier 3 — Verification

Every definition, cutoff, and era anchor must come from a verified source — a clinical guideline, a peer-reviewed paper with DOI, or an established registry data dictionary. Never take a phenotype threshold from the model's prior or a reference from memory. Before finalizing, run the bundled reference check on the accumulated BibTeX to confirm every citation exists in PubMed/CrossRef. A choice with no canonical source is flagged `Ad-hoc: yes`, justified in 1-2 sentences, and confirmed by the user before it propagates into `/write-protocol` or `/analyze-stats`.

## Output Template

Write `{project_root}/variable_operationalization.md` (or the path the user specifies) from `templates/variable_operationalization.md`. Required structure:

1. **Header**: research question, cohort type, date, author
2. **Operationalization table** — one row per variable:

   | Variable | Role | Value source | Dict. sheet & row | Dict. verbatim | Canonical source | Definition | Cutoff | DB vars | Implementation | Ad-hoc? |

   - `Role`: exposure / outcome / covariate / eligibility
   - `Value source`: the process that produced the value the analysis uses: `registry` (recorded
     in routine care or by a registry curator), `study read` (produced under this protocol; name
     the reading form and version), `abstracted` (copied from charts or reports by the study team;
     name the document type), or `derived` (computed by the study team; cite the input rows).
     See Failure Mode 5
   - `Dict. sheet & row`: e.g. `5-1.복부초음파 r12` — mandatory if a DB dictionary exists
   - `Dict. verbatim`: full code→meaning string copied from the dictionary — mandatory under the same condition
   - `Canonical source`: BibTeX key (e.g., `@rinella2023_aasld_masld`), so downstream skills can re-verify
   - `Definition`: one line, verbatim from the guideline where possible
   - `Cutoff`: numeric + units
   - `DB vars`: exact dictionary column names used
   - `Implementation`: SQL/pandas-style pseudocode (e.g., `bmi>=25 & (b_tg>=150 | b_hdl<40)`)
   - `Ad-hoc?`: yes/no. If yes, justification below the table

3. **Ad-hoc justifications** — for each yes row
4. **Mapping gaps** — variables in the protocol with no DB equivalent; list proxy / omit / request decisions
5. **References** — BibTeX block

Out of scope: statistical analysis → `/analyze-stats`; manuscript drafting → `/write-paper`; data cleaning / missingness → `/clean-data`; sample size → `/calc-sample-size`.

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `create_note` and `update_note`. Tool names may carry a
prefix. If there is no such connector, skip this section silently and work
exactly as the rest of this skill says.

**When:** after `variable_operationalization.md` is written, the reference
check of Tier 3 has run, and the user has confirmed every ad-hoc choice.
List the mapping gaps and the questions for the database owner as open
questions in the note.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the variable definition table. If there is one,
   offer to update it (`update_note`) instead of making a second one.
2. **Ask once, before the first write,** in two or three lines: that you can
   save the variable definition table as a note, its title, the space
   (`list_spaces`; suggest one, let the user pick), and who will be able to
   see it. A new note is private to the user unless the tool is told
   otherwise: say so, and offer to share it with the space if teammates
   should read it. If the user already answered the AgentTask question for
   this job earlier in this session, use that answer and don't ask again. If
   they say no, go on without AgentTask and don't ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the variable definition table as delivered, and the
   open questions or next steps; write "None" if there are none.
4. **Say what was saved,** with its link.

Never put secrets, keys or private customer data in a note, task or comment.
This step changes nothing else in this skill: it comes after the skill's own
result and does not replace any file or message the skill asks for. If a
call to AgentTask fails, say so in one line and carry on.

## Failure Modes to Avoid

1. **Column-first framing** — starting from what columns exist, then picking a definition that matches. Always flip: definition first, then map. Tier 0 still applies once a column is picked: quote its codebook entry verbatim before using its values.
2. **Cutoff drift** — using a different cutoff than the cited guideline without justification (e.g., BMI≥23 cited as WHO Asian while text says ≥25).
3. **Mixing eras** — 2020 MAFLD criteria with 2023 MASLD criteria in the same analysis. Pick one and note why.
4. **Dose/duration structural-missingness** — operationalizing a dose/duration covariate (pack-years, alcohol grams/week) anchored to a categorical exposure (smoking status, alcohol use) without specifying what the *reference level* (never-smoker, never-drinker) does to the dose. A never-smoker's pack-years is a structural zero, not a missing value (a duration such as years since cessation is not applicable to a never-smoker, not zero); conflating the two collapses the analytic sample under complete-case modeling and lets MICE fabricate a non-zero dose for the unexposed. Operationalize it explicitly — add a row with `Role = covariate` and `Implementation = "IF status == 'never' THEN dose = 0 ELSE measured_value"` — and choose from the estimand and each variable's role whether to adjust on the categorical **status** variable, the continuous **dose**, or both. `/clean-data` (categorical-implied-zero flag) and `/analyze-stats` ("Covariate Pitfalls") enforce this downstream.
5. **Registry value taken for a study value** — when the protocol requires a study read (blinded readers, a reference standard, a re-measurement), a registry column for the same construct does not replace it, and the registry's completeness says nothing about when the study value will exist. Mark the row `Value source = study read`, and record in the protocol: what readers are blinded to (per the protocol), whether the design yields an agreement estimate (`/analyze-stats` agreement guide), and the read's prerequisites (image or record access, reader assignment) as timeline blockers. If an eligibility criterion is a study read, the cohort is not fixed until the read is done.
6. **No time axis at the analysis unit** — when the analysis unit is an exam, visit or episode and a variable depends on timing (exposure before or after the unit), a one-row-per-patient form whose event dates cannot be linked to each unit's date cannot answer the before/after question, however complete it looks. For each timing-dependent variable, record the unit's index date (on the form or in a table linked by the unit's key) and which events the estimand uses, and the rule for selecting among them; flag units whose value that rule leaves undetermined, and where the recorded dates cannot establish the order, leave it indeterminate.
7. **Chart abstraction checked only against its own source** — checks against the pasted text (quote present, terms found, dates match) confirm only the properties they test; they cannot show what the text omits, or that it belongs to the patient. For variables the primary analysis depends on, compare against the linked source record for extraction accuracy, and record which source each value came from; that comparison does not find events the source never recorded, so state what the verification covered and what it did not. Identical passages of source text under different patients may be copy errors; confirm them against the record.
