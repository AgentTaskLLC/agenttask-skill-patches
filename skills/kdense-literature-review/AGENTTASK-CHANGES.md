# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/K-Dense-AI/scientific-agent-skills
- Source: https://github.com/K-Dense-AI/scientific-agent-skills/tree/157fc7be3a4b6784821be0b58fa19d69b26990e0/skills/literature-review
- Licence: MIT (full text in LICENSE-UPSTREAM)
- Date: 2026-12-31

## What changed

- `SKILL.md`: edited. The OpenRouter key, the diagram command and the Parallel search tool were removed; the assistant's own web search and Mermaid or SVG drawing take their place; the note about the author's checks now says they are the author's; the line at the top says the copy was modified.
- `references/core_workflow.md`: edited. Parallel search and extract commands replaced with steps for the assistant's own web search.
- `references/example_workflow.md`: edited. Two Parallel commands became two example queries for the assistant; one mention of a Parallel option was removed.
- `references/search_and_citation.md`: edited. The supplementary web search section was rewritten in the same way.
- `scripts/generate_schematic.py`: removed. It only started the script below.
- `scripts/generate_schematic_ai.py`: removed. Its only job was to make and review images through OpenRouter.
- `LICENSE-UPSTREAM`: added. True copy of the author's licence file (`LICENSE.md` in the repository).
- `AGENTTASK-CHANGES.md`: added. This list.

## What this copy can no longer do

- It no longer makes AI-generated images.
- It no longer runs Parallel searches or page extraction; web coverage depends on the assistant's own search.

## Left as the author wrote it

- The citation check still contacts the public services doi.org and api.crossref.org, and the database guide names other public paper databases.

## AgentTask step (added 2026-12-31)

One section, "AgentTask (optional)", was added to `SKILL.md`, after "Core Workflow". With an AgentTask connector in the session, it offers to save the finished literature review as a note, after a search for an existing note and one question to the user. Without a connector the section is skipped. Nothing else was changed or removed for this.
