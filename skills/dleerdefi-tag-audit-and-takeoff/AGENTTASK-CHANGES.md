# What AgentTask changed

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/dleerdefi/claude-code-construction
- Source: https://github.com/dleerdefi/claude-code-construction/tree/88e0edb22be21335beef918e7d04ec0a2202ac83/skills/tag-audit-and-takeoff
- Licence: MIT (LICENSE-UPSTREAM, copied from the repository root)
- Date of the changes: 2026-12-31

## Changes

- `SKILL.md`, Steps 0 and 8 and the rules: the command that sent detections to the AgentCM server was removed. The skill writes the payload files, and the table of outcomes is used only if the user pastes the answer back.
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
- Tags it finds do not appear in AgentCM until the user sends the payload.

## AgentTask step (added 2026-12-31)

One section, "AgentTask (optional)", was added to `SKILL.md`, after "Completeness Metrics". With an AgentTask connector in the session, it offers to save the takeoff summary as a note and to create one linked task with one subtask for each of the gaps to check, after a search for existing ones and one question to the user. Without a connector the section is skipped. Nothing else was changed or removed for this.
