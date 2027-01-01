# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/anthropics/knowledge-work-plugins
- Source: https://github.com/anthropics/knowledge-work-plugins/tree/ac1fedc80c3113d3e2dee55b7c5a17ff887d0c25/partner-built/brand-voice/skills/discover-brand
- Licence: MIT (see LICENSE-UPSTREAM)
- Date: 2026-12-31

## What was changed

- `references/discover-brand-agent.md`: added. It is the author's `partner-built/brand-voice/agents/discover-brand.md` from the same repository and revision. Two file paths in it were corrected.
- `SKILL.md`, step 4 and introduction: "launch the discover-brand agent" now points to that file, because the agent is not installed with the skill.
- `SKILL.md`, step 2 and error handling: with no connected document platform the skill asks for uploaded or pasted files, where it used to stop.
- `SKILL.md`, steps 5 and 6 and "Integration with Other Skills": the command for generating guidelines and the companion skills are marked as separate and optional.
- `LICENSE-UPSTREAM` is the MIT licence in `partner-built/brand-voice/`, which covers this plugin.
- `SKILL.md`: one line added at the top to say this copy is modified.
- `LICENSE-UPSTREAM` and `AGENTTASK-CHANGES.md`: added.

## What this copy can no longer do

- Start the author's packaged agent with its own model and turn limit.
- Run the author's guideline-generation and enforcement skills, which are separate.

## AgentTask step (added 2026-12-31)

One section, "AgentTask (optional)", was added to `SKILL.md`, after "6. Offer Next Steps". With an AgentTask connector in the session, it offers to save the brand discovery report as a note, after a search for an existing note and one question to the user. Without a connector the section is skipped. Nothing else was changed or removed for this.
