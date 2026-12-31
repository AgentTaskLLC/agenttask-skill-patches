# AgentTask changes

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/mronkko/claude-academic-research
- Source: https://github.com/mronkko/claude-academic-research/tree/9f4c4c1b892b67205feb8cecb5b29f3a4aa12146/skills/grounded-citations
- Commit: 9f4c4c1b892b
- Licence: MIT (see LICENSE-UPSTREAM)
- Date: 2026-12-31

## What was changed

- `shared/glossary.md` (shortened) and `shared/templates/` added from the same revision; the skill refers to them.
- `SKILL.md`: removed the table of search-database servers (OpenAlex, Semantic Scholar, Scopus, Web of Science). The assistant searches the web and opens the publisher's page.
- `SKILL.md`: added how to work from a `references.bib` export without a Zotero connection.
- `SKILL.md`: the tests, new Zotero items and notes are proposed first instead of being written unasked.

## What this copy can no longer do

- No direct search in Scopus, Web of Science, OpenAlex or Semantic Scholar.
