# AgentTask changes

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/nitinjain999/platform-skills
- Source: https://github.com/nitinjain999/platform-skills/tree/3a8e52688150d4a6988345abe5491675b5f4f4b2/skills/github-actions
- Commit: 3a8e52688150
- Licence: Apache-2.0 (see LICENSE-UPSTREAM)
- Date: 2026-12-31

## What was changed

- Added from the same repository revision: `references/github-actions.md`, `references/composite-actions.md` and `examples/github-actions/`. The author keeps these at the repository root, so the skill folder alone was incomplete.
- `SKILL.md`: `/platform-skills:github-actions` is now `/github-actions`, because this copy is one skill and not the whole plugin. Editorial "full-plugin-only" markers removed from `references/composite-actions.md`.
- `examples/github-actions/composite-actions/README.md`: removed a link to the author's separate composite-actions skill.
- `SKILL.md`: added one line that the author's other skills are separate and optional.
- `NOTICE`: added, copied from the root of the source repository.
- `SKILL.md`: one line added at the top that says this copy was modified.
- `LICENSE-UPSTREAM` and `AGENTTASK-CHANGES.md`: added.

## What this copy can no longer do

- It does not include the author's other `/platform-skills:` skills that it mentions as next steps.

## AgentTask step (added 2026-12-31)

One section, "AgentTask (optional)", was added to `SKILL.md`, after "Mode: review". With an AgentTask connector in the session, it offers to create one task for the workflow review with one subtask for each of the findings to fix, after a search for an existing task and one question to the user. It tells the user that the results can hold personal, legal or financial details. Without a connector the section is skipped. Nothing else was changed or removed for this.
