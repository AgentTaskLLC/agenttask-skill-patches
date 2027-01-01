# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/K-Dense-AI/scientific-agent-skills
- Source: https://github.com/K-Dense-AI/scientific-agent-skills/tree/157fc7be3a4b6784821be0b58fa19d69b26990e0/skills/research-lookup
- Licence: MIT (full text in LICENSE-UPSTREAM)
- Date: 2026-12-31

## What changed

- `scripts/research_lookup.py`: deleted. Its only job was to send questions to Parallel and to Perplexity through OpenRouter.
- `references/api-contracts.md`, `README.md`: deleted. They documented those services.
- `SKILL.md`: backend routing, setup, keys, chat, fallback and batch commands removed; the search and reading steps are now done by the assistant; added the input format and a short local command for the packet script. The quality rules and the manuscript guidance are the author's.
- `scripts/manuscript_packet.py`: two wording changes, no change to what it computes.

## What this copy can no longer do

- No automatic batched searching or page extraction; coverage depends on the assistant's own web search.
- No provider-made deep research report and no confidence data from a provider.

## AgentTask step (added 2026-12-31)

One section, "AgentTask (optional)", was added to `SKILL.md`, after "Failure handling". With an AgentTask connector in the session, it offers to save the research packet as a note, after a search for an existing note and one question to the user. Without a connector the section is skipped. Nothing else was changed or removed for this.
