# Glossary

Compact reference for the acronyms and tooling terms the
academic-research project's skills use. Each entry is one sentence —
enough to anchor the term on first encounter; deeper context lives
in the skill that introduces it. Skills are loaded independently by
the AI agent harness (Claude Code, Gemini Antigravity / Gemini CLI, or
Codex), so each skill *also* defines critical terms on first use within
itself; this file is the canonical longer entry.

## Tooling and infrastructure

- **MCP** — *Model Context Protocol*. The standard the AI agent
  harness (Claude Code, Gemini, or Codex) uses to talk to "MCP servers" —
  small helper programs the agent calls in the background.
- **MCP server** — a small helper process the agent can call. Example:
  a Zotero server.
- **Skill** — a prose rule-book the harness loads when a user's
  request matches the skill's trigger phrases. Skills tell the agent
  *how* to approach a task; they do not contain executable code.
- **glob** — a shell-pattern wildcard like `*.py` or
  `./scripts/...`. Globs expand to multiple paths;
  passing one to `python3` errors with "ambiguous arguments".

## Reference data + databases

- **BBT** — *Better BibTeX*, a Zotero plugin. Generates citation
  keys (e.g. `smith2020Foo`) automatically as items are added, and
  exposes a local JSON-RPC endpoint at
  `http://127.0.0.1:23119/better-bibtex/json-rpc` plus a bibtex
  library export at `/better-bibtex/library/{id}/library.bibtex`.
- **BBT key / citation key** — the short identifier BBT generates
  for a Zotero item, used in manuscripts as `@brownUsingDailyStock1985`.
  When two items would collide on author / year / first significant
  title word, BBT appends lower-case suffixes — `…1985`, `…1985a`,
  `…1985b`, etc. The suffix is part of the key; never strip it.
- **DOI** — *Digital Object Identifier*, e.g. `10.1016/j.respol.
  2020.104010`. The canonical identifier for a journal article;
  most pipeline scripts key off DOI for dedup and lookups.
- **ISSN** — *International Standard Serial Number*, the journal
  identifier (e.g. `0883-9026`). Most databases return the
  hyphenated 8-digit L-form; Scopus returns the bare 8-digit form
  (`08839026`). The pipeline normalises both to L-form for
  cross-database dedup; the normalisation helper lives in the
  scripts, not in this glossary.
- **Scopus** — Elsevier's curated citation database. Needs a subscription.

## Scholarly / publisher terms

- **CSL** — *Citation Style Language*. XML files that describe how
  a citation should be formatted (APA, Chicago, MLA, …). Pandoc /
  Quarto consume them via `--csl=<file>` or YAML `csl:`.
- **OOXML** — *Office Open XML*, the zipped-XML format of `.docx`
  files. Tracked changes are `w:ins` / `w:del` elements in
  `word/document.xml`; a Zotero citation is a complex field
  (`w:fldChar` begin / separate / end). Edited by `word-zotero-track-changes`.
- **Link resolver / OpenURL**: the service that answers "which licensed
  routes does my institution have to this article?".
- **TDM** — *Text and Data Mining*. Elsevier's TDM API
  (`api.elsevier.com/content/article/doi/...`) is meant for
  programmatic full-text access; the plugin uses it instead of
  scraping ScienceDirect.

## Journal-ranking sources

- **ABS** — *Chartered Association of Business Schools*. Their
  Academic Journal Guide (AJG) ranks management-discipline journals
  on a 1-2-3-4-4* scale. The plugin's `build_journal_list_from_abs.py`
  reads the AJG xlsx.
- **JCR** — *Journal Citation Reports*. Clarivate's impact-factor
  ranking. No `_from_jcr.py` shipped yet; the architecture is
  source-agnostic so a sibling script could be added.
- **FNEGE** — French national journal-ranking. Same pattern.
- **ABDC** — *Australian Business Deans Council*. Same pattern.
- **CiteScore** — Scopus's metric. Per-database ranking, not a
  separate authoritative list.

## Review conventions

- **PRISMA** — *Preferred Reporting Items for Systematic Reviews
  and Meta-Analyses*. The reporting standard the systematic-review
  skill follows. Defines the search → screen → code → extract flow
  the pipeline orchestrates.
- **Tag prefix** — the per-review namespace every Zotero tag the
  pipeline writes is filed under, declared as `TAG_PREFIX` in the
  project's `screening_config.py` and mandatory. A review with
  `TAG_PREFIX = "agentic-ai"` writes `agentic-ai/abstract:include`.
  It exists because one Zotero library usually holds several reviews:
  the prefix is what lets the tag selector show one review's tags, and
  what stops two reviews writing contradictory decisions into the same
  `abstract:*` family. Tags stating a fact about the *paper* rather than
  this review's opinion of it — `predatory:flag`, `retracted:flag`,
  `pdf:*` — stay unprefixed on purpose, so reviews sharing a library
  share them.
- **Stage tag** — Zotero tag with a `<prefix>/stage:value` shape that
  records pipeline position: `agentic-ai/abstract:include`,
  `agentic-ai/fulltext:exclude`, `agentic-ai/qa-adjudicated-include`,
  etc. Tags are the authoritative state; CSV logs are run-history.
- **FE-code** — *Full-text exclusion code*. Reasons for excluding
  at full-text screening: FE2 (book chapter), FE3 (other
  non-journal), FE6 (no fulltext available), and project-specific
  codes defined in `screening_config.py`. Surfaces in the audit
  report grouped by `pdf_fetch_log` cause.

