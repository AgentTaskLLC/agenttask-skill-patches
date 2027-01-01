# What AgentTask changed

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/pedrohcgs/claude-code-my-workflow
- Source: https://github.com/pedrohcgs/claude-code-my-workflow/tree/fe7077463c06e6d1572bb6c13d1b00525a4ff28e/.claude/skills/review-paper
- Mirrored revision: fe7077463c06
- Licence: MIT (copied from `LICENSE` as LICENSE-UPSTREAM)
- Date of changes: 2026-12-31

## Changes

- `agents/` (editor, two referees, claim verifier), `references/` (journal profiles, report formats, findings schema), four files in `rules/`, `templates/journal-profile-template.md` and `scripts/validate-findings.py`: copied in from the same repository and revision, because the skill reads or runs them.
- `SKILL.md` and copied files: `.claude/...` and `../../` paths rewritten to this folder. `scripts/validate-findings.py`: the path to its schema changed to match.
- Links to files that are not included were turned into plain text (17). The `paths:` header was removed from the copied rule files.
- `SKILL.md`: added a short section saying what is in the folder, how to start an agent that is not registered, and that the author's other skills are not included.
- `SKILL.md`: removed the closing offer to file findings as GitHub issues, which needs another skill. The pointer to the author's model-choice rule was replaced by one plain sentence.
- `SKILL.md`: put quotation marks around the description in the front matter, because it contains a colon.
- The credit to Hugo Sant'Anna's clo-author is kept.
- `SKILL.md`: added the one-line notice at the top.
- Added `LICENSE-UPSTREAM` and this file.

## What this copy can no longer do

- It does not file GitHub issues.
- Checks that belong to the author's other skills (code review, number audit, replication package) run only if those skills are installed.

## AgentTask step (added 2026-12-31)

One section, "AgentTask (optional)", was added to `SKILL.md`, after "Findings are validated, not just written (v2.5)". With an AgentTask connector in the session, it offers to save the final manuscript review as a note and to create one linked task with one subtask for each of the major concerns still open, after a search for existing ones and one question to the user. Without a connector the section is skipped. Nothing else was changed or removed for this.
