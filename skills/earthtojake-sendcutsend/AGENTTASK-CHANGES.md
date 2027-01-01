# AgentTask changes

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/earthtojake/text-to-cad
- Source: https://github.com/earthtojake/text-to-cad/tree/644b13f8a41a7acc72084fa234176a861577904b/skills/sendcutsend
- Commit: 644b13f8a41a
- Licence: MIT (see LICENSE-UPSTREAM)
- Date: 2026-12-31

## What was changed

- `SKILL.md`, Setup: the original installs or updates the `cad` program without asking. It now explains the program and its usage data, and waits for a yes.
- `SKILL.md`, Setup: `DO_NOT_TRACK=1` is set for every `cad` command, unless the person wants it otherwise.
- `SKILL.md`, Setup: added how to work without `cad`.
- `SKILL.md`, bending section: points to the reference file in this folder.
- `references/manufacturing-sheet-metal.md` added from the author's cad skill at the same revision, because this skill refers to it; two links to a file that is not included were replaced with plain text.
- `SKILL.md`: one line added at the top that says this copy was modified.
- `LICENSE-UPSTREAM` and `AGENTTASK-CHANGES.md`: added.

## What this copy can no longer do

- It does not install `cad` by itself. Without it, some measurements must come from the user.

## AgentTask step (added 2026-12-31)

One section, "AgentTask (optional)", was added to `SKILL.md`, after "Compare and report". With an AgentTask connector in the session, it offers to save the preflight report as a note and to create one linked task with one subtask for each of the next edits, after a search for existing ones and one question to the user. Without a connector the section is skipped. Nothing else was changed or removed for this.
