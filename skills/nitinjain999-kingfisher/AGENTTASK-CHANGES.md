# What AgentTask changed

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/nitinjain999/platform-skills
- Source: https://github.com/nitinjain999/platform-skills/tree/3a8e52688150d4a6988345abe5491675b5f4f4b2/skills/kingfisher
- Mirrored revision: 3a8e52688150
- Licence: Apache-2.0 (copied from `LICENSE` as LICENSE-UPSTREAM)
- Date of changes: 2026-12-31

## Changes

- `references/kingfisher.md`: copied in from the same repository and revision, because the skill tells the assistant to read it first and it was outside the folder.
- `SKILL.md`: added one sentence saying that `/platform-skills:<name>` commands for other topics are separate skills that are not included.
- `SKILL.md` and `references/kingfisher.md`: removed the steps that looked for the hook script in a clone of the author's repository. The script is in this folder.
- `SKILL.md`: added the one-line notice at the top.
- Added `LICENSE-UPSTREAM`, `NOTICE` and this file.

## What this copy can no longer do

- Nothing was removed. Hand-offs to the author's other skills only work if those are installed.

## AgentTask step (added 2026-12-31)

One section, "AgentTask (optional)", was added to `SKILL.md`, after "Mode: triage". With an AgentTask connector in the session, it offers to create one task for the secret findings with one subtask for each of the findings that still need action, after a search for an existing task and one question to the user. It tells the user that the results can hold personal, legal or financial details. Without a connector the section is skipped. Nothing else was changed or removed for this.
