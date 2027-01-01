# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/yennanliu/InvestSkill
- Source: https://github.com/yennanliu/InvestSkill/tree/4d61af4ae5545a8fae8a78642c4f1a56ea3a20ec/plugins/us-stock-analysis/skills/research-bundle
- Licence: MIT (the author's licence is in LICENSE-UPSTREAM)
- Date: 2026-12-31

## What was changed

- SKILL.md: added the missing `name` field and replaced the description, which said the skill was deprecated.
- SKILL.md: removed the redirect to `full-report`, the old-to-new command table and the list of that skill's depth modes, because `full-report` is not in this folder. The author retired this skill in favour of `full-report`.
- SKILL.md: added a short opening that tells the assistant to carry out the author's five phases itself, to give sources and dates, and to mark a phase "not assessed" when figures are missing.
- SKILL.md: "skills" now reads "phases" in the conflict rules. The weights, phases, conflict rules and signal block are the author's.

## What this copy can no longer do

- No depth settings, HTML report or separate analysis modules; those belong to `full-report`.

## AgentTask step (added 2026-12-31)

One section, "AgentTask (optional)", was added to `SKILL.md`, after "Signal Output". With an AgentTask connector in the session, it offers to save the research thesis and its scores as a note, after a search for an existing note and one question to the user. Without a connector the section is skipped. Nothing else was changed or removed for this.
