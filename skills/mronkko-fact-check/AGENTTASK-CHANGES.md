# AgentTask changes

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/mronkko/claude-academic-research
- Source: https://github.com/mronkko/claude-academic-research/tree/9f4c4c1b892b67205feb8cecb5b29f3a4aa12146/skills/fact-check
- Commit: 9f4c4c1b892b
- Licence: MIT (see LICENSE-UPSTREAM)
- Date: 2026-12-31

## What was changed

- `shared/verifying-citations.md` added: the author's `verifying-citations` skill, which this skill requires. It now also accepts PDFs and a bibliography file from the user, and names no plugin script.
- `shared/templates/test_common.py` and `test_citations.py` added from the author's templates. One hint text that named a plugin script was changed.
- `SKILL.md`: removed the check that stopped the skill when the author's plugin and its API keys were not set up. The skill now works with Zotero, attached PDFs or the publisher's page.
- `SKILL.md`: the tests are offered to the user instead of being installed on the first run.

## What this copy can no longer do

- It does not fetch missing PDFs from publishers. The user attaches them.

## AgentTask step (added 2026-12-31)

One section, "AgentTask (optional)", was added to `SKILL.md`, after "Regression backstop". With an AgentTask connector in the session, it offers to save the fact-check report as a note and to create one linked task with one subtask for each of the MAJOR and UNVERIFIABLE claims, after a search for existing ones and one question to the user. Without a connector the section is skipped. Nothing else was changed or removed for this.
