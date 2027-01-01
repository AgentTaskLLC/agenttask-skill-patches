# AgentTask changes

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/nitinjain999/platform-skills
- Source: https://github.com/nitinjain999/platform-skills/tree/3a8e52688150d4a6988345abe5491675b5f4f4b2/skills/cluster-upgrade
- Commit: 3a8e52688150
- Licence: Apache-2.0 (see LICENSE-UPSTREAM)
- Date: 2026-12-31

## What was changed

- Added from the same repository revision: `references/cluster-upgrade.md`. The author keeps these at the repository root, so the skill folder alone was incomplete.
- `references/cluster-upgrade.md`: `/platform-skills:cluster-upgrade` is now `/cluster-upgrade`, because this copy is one skill and not the whole plugin.
- `SKILL.md`: added one line that the author's other skills are separate and optional.
- `NOTICE`: added, copied from the root of the source repository.
- `SKILL.md`: one line added at the top that says this copy was modified.
- `LICENSE-UPSTREAM` and `AGENTTASK-CHANGES.md`: added.

## What this copy can no longer do

- It does not include the author's other `/platform-skills:` skills that it mentions as next steps.

## AgentTask step (added 2026-12-31)

One section, "AgentTask (optional)", was added to `SKILL.md`, after "Output format". With an AgentTask connector in the session, it offers to save the cluster upgrade plan as a note and to create one linked task with one subtask for each of the upgrade phases, after a search for existing ones and one question to the user. Without a connector the section is skipped. Nothing else was changed or removed for this.
