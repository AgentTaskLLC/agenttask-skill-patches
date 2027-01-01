# AgentTask changes

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/mronkko/claude-academic-research
- Source: https://github.com/mronkko/claude-academic-research/tree/9f4c4c1b892b67205feb8cecb5b29f3a4aa12146/skills/systematic-review
- Commit: 9f4c4c1b892b
- Licence: MIT (see LICENSE-UPSTREAM)
- Date: 2026-12-31

## What was changed

- `SKILL.md`: removed the choice of a screening model and its providers (Anthropic, Google, OpenAI, OpenRouter, gateways and local servers), the connection checks and the cost steps. The assistant screens and codes the papers itself.
- `SKILL.md`: removed the database API keys (Web of Science, Scopus, OpenAlex, Semantic Scholar) and the scripted search. The user uploads database exports; open sources can be added by web search.
- `SKILL.md`: removed the plugin setup check, the MCP server tools, the pipeline scripts, the autonomous mode, the environment variables and the test suite, which are not in this folder.
- `SKILL.md`: decisions are kept in CSV logs; Zotero tags are optional. The author's tag names are kept.
- `SKILL.md`: the scope brief, search rules, screening protocol, coding protocol, three-evaluator QA, human adjudication and PRISMA checks are the author's, shortened and adjusted.
- `SKILL.md`: added batch sizes, page references for coded values and a note to disclose AI use.

## What this copy can no longer do

- No scripted search or import from Scopus, Web of Science, OpenAlex or Semantic Scholar.
- No bulk screening of thousands of records in the background.
- No automatic PDF download.

## AgentTask step (added 2026-12-31)

One section, "AgentTask (optional)", was added to `SKILL.md`, after "Results and data integrity". With an AgentTask connector in the session, it offers to save the PRISMA counts and the QA review log as a note, after a search for an existing note and one question to the user. Without a connector the section is skipped. Nothing else was changed or removed for this.
