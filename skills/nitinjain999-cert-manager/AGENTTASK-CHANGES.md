# AgentTask changes

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/nitinjain999/platform-skills
- Source: https://github.com/nitinjain999/platform-skills/tree/3a8e52688150d4a6988345abe5491675b5f4f4b2/skills/cert-manager
- Commit: 3a8e52688150
- Licence: Apache-2.0 (see LICENSE-UPSTREAM)
- Date: 2026-12-31

## What was changed

- Added from the same repository revision: `references/cert-manager.md`. The author keeps these at the repository root, so the skill folder alone was incomplete.
- `SKILL.md` and `references/`: `/platform-skills:cert-manager` is now `/cert-manager`, because this copy is one skill and not the whole plugin.
- `SKILL.md`: removed the closing line that offers to write a log with the author's separate `self-improve` skill.
- `SKILL.md`: added one line that the author's other skills are separate and optional.
- `NOTICE`: added, copied from the root of the source repository.
- `SKILL.md`: one line added at the top that says this copy was modified.
- `LICENSE-UPSTREAM` and `AGENTTASK-CHANGES.md`: added.

## What this copy can no longer do

- It does not include the author's other `/platform-skills:` skills that it mentions as next steps.

## AgentTask step (added 2026-12-31)

One section, "AgentTask (optional)", was added to `SKILL.md`, after "Output format". With an AgentTask connector in the session, it offers to create one task for the cert-manager review with one subtask for each of the findings to fix, after a search for an existing task and one question to the user. It tells the user that the results can hold personal, legal or financial details. Without a connector the section is skipped. Nothing else was changed or removed for this.
