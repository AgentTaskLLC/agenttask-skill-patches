# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/zubair-trabzada/geo-seo-claude
- Source: https://github.com/zubair-trabzada/geo-seo-claude/tree/989cae01e8ebbc42a9ec798eb9e7cb423f5ec89c/geo
- Licence: MIT (the author's licence is in LICENSE-UPSTREAM)
- Date: 2026-12-31

## What was changed

- SKILL.md: removed the `/geo update` command and its sub-skill, which downloaded the newest outside code and overwrote the installed files.
- SKILL.md: sub-skill paths now point to `shared/`, agent briefs to `agents/`, and the PDF files to `templates/` in this folder; `/geo page` and `/geo quick`, which had no file upstream, got one line each on how to do them.
- SKILL.md: if subagents are not available, the five analyses are done one after another; asks before installing pandoc or Python packages.
- SKILL.md and shared/geo-report-pdf.md: removed the Chrome option that switches the browser's sandbox off.
- shared/: added the author's 14 sub-skill files from `skills/geo-*/SKILL.md` at the same revision. Unchanged except geo-report-pdf.md (paths, sandbox, fonts, ask before installing) and geo-schema.md (script path).
- agents/: added the author's five agent briefs; one script path changed in geo-schema.md.
- scripts/fetch_page.py: added from the author's `scripts/`; only the install hint in its error message was changed.
- templates/: added the author's PDF template and stylesheet; the line that loaded fonts from Google's font server was removed from the stylesheet.
- Not included: the author's local dashboard, white-label files and other helper scripts, which the instructions never call.

## What this copy can no longer do

- Update itself from the author's repository.
- Open the author's local prospect dashboard.

## AgentTask step (added 2026-12-31)

One section, "AgentTask (optional)", was added to `SKILL.md`, after "PDF Report Generation". With an AgentTask connector in the session, it offers to save the GEO report as a note and to create one linked task with one subtask for each of the action plan items, after a search for existing ones and one question to the user. Without a connector the section is skipped. Nothing else was changed or removed for this.
