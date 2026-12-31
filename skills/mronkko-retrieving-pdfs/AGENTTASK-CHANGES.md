# AgentTask changes

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/mronkko/claude-academic-research
- Source: https://github.com/mronkko/claude-academic-research/tree/9f4c4c1b892b67205feb8cecb5b29f3a4aa12146/skills/retrieving-pdfs
- Commit: 9f4c4c1b892b
- Licence: MIT (see LICENSE-UPSTREAM)
- Date: 2026-12-31

## What was changed

- `shared/plugin/` added: the author's scripts, setup wizard, optional MCP server and templates from the same revision, because the skill runs them. The cluster, developer and Word track-changes scripts were left out.
- Removed from that copy: `abstract_screen.py`, `fulltext_code.py`, `highlight_quotes.py`, `run_manifest.py`, `run_manifest_batch.py`. They send papers to language-model providers or a compute cluster, and this skill does not need them. `mcp/tool_registry.py` no longer lists them or the Word tools.
- `shared/glossary.md` added; the skill refers to it.
- `SKILL.md`: plugin paths now point to `shared/plugin/`, and a section explains the one-time setup and which questions to skip.
- `SKILL.md`: states that paid downloads need a yes to the count and the cost, and that the browser is installed only after a yes.

## What this copy can no longer do

- It does not screen or code papers with a language-model provider.
