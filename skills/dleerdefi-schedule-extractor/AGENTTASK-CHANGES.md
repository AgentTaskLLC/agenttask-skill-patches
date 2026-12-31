# What AgentTask changed

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/dleerdefi/claude-code-construction
- Source: https://github.com/dleerdefi/claude-code-construction/tree/88e0edb22be21335beef918e7d04ec0a2202ac83/skills/schedule-extractor
- Licence: MIT (LICENSE-UPSTREAM, copied from the repository root)
- Date of the changes: 2026-12-31

## Changes

- `scripts/xlsx_to_changeset.py`: deleted. Its only job was to read rows from the AgentCM server and compare them with an edited workbook.
- `SKILL.md`, "Schedule Reconciliation": removed, because it needs that script and the server.
- `SKILL.md`, Step 6: writes the payload file and stops. The command that sent it was removed.
- `shared/`: added. The plugin's own shared scripts, reference files, `bin/` helpers and package list, from the same repository and revision, so the skill works outside the plugin.
- `shared/skills/` and `shared/reference/construction-guide.md`: added. The few files of sister skills that the shared text points to.
- `shared/bin/construction-python`: it created a Python environment and installed packages on first use without asking. It now does that only when `CONSTRUCTION_SKILLS_BOOTSTRAP=1` is set.
- `shared/requirements.txt`: `claude-agent-sdk` was removed; no included script uses it.
- `shared/reference/agentcm-mode.md`: the command that sent project data to the AgentCM server was replaced with saving a file for the user.
- All files: paths that needed the installed plugin now point to `shared/`, and `/construction:` prefixes on skill names were dropped.
- `SKILL.md`: one line added at the top that says this copy was modified.
- `LICENSE-UPSTREAM` and `AGENTTASK-CHANGES.md`: added.

## What this copy can no longer do

- It never sends anything to an AgentCM server. AgentCM is an optional app; the files it leaves in a project folder are still read, and payloads for it are saved for the user to send.
- It does not install Python packages by itself.
- It cannot turn edits made in the exported workbook into changes in AgentCM.
