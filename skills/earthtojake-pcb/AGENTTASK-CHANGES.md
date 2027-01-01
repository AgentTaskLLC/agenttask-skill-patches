# What AgentTask changed

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/earthtojake/text-to-cad
- Source: https://github.com/earthtojake/text-to-cad/tree/644b13f8a41a7acc72084fa234176a861577904b/skills/pcb
- Licence: MIT (LICENSE-UPSTREAM, copied from the repository root)
- Date of the changes: 2026-12-31

## Changes

- `SKILL.md`, Setup: every command now runs with `DO_NOT_TRACK=1` and `CAD_UPDATE_CHECK=0`, the settings the author provides, so the tool sends no usage statistics or crash reports and does not check for updates.
- `SKILL.md`, Setup: installing or updating the `cad` tool now needs the person's yes first, and the install names the version the skill was written for.
- `SKILL.md`, Setup: asks before the one-time download of the KiCad build that `cad` uses (about 100 MB to download, 340 MB on disk).
- `SKILL.md`: one line added at the top that says this copy was modified.
- `LICENSE-UPSTREAM` and `AGENTTASK-CHANGES.md`: added.

## What this copy can no longer do

- Nothing in the author's method was removed. The free `cad` tool still has to be installed from the Python package index, so the first setup needs the internet.
- It does not update the tool by itself.

## AgentTask step (added 2026-12-31)

One section, "AgentTask (optional)", was added to `SKILL.md`, after "Before ordering". With an AgentTask connector in the session, it offers to save the board review report as a note and to create one linked task with one subtask for each of the findings to fix, after a search for existing ones and one question to the user. Without a connector the section is skipped. Nothing else was changed or removed for this.
