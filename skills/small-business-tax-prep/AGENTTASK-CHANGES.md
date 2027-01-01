# What AgentTask changed

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/anthropics/knowledge-work-plugins
- Source: https://github.com/anthropics/knowledge-work-plugins/tree/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/tax-prep
- Licence: Apache-2.0 (LICENSE-UPSTREAM, copied from the repository root)
- Date of the changes: 2026-12-31

## Changes

- `shared/plugin/shared/`: added. The rule files this skill reads, copied from `small-business/shared/` in the same repository and revision. All are unchanged except `connector-neutrality.md` (see below).
- `shared/plugin/skills/`: added. Copies of the companion skills this one calls (month-end-prep, tax-season-organizer). Each `SKILL.md` was renamed `GUIDE.md` so assistants do not load it as a separate skill; the text is the author's except for the two edits below.
- `SKILL.md`: paths to the shared rule files now point inside this folder.
- `SKILL.md`: the last section offered to build a connection through Zapier with a skill that is not here. It now asks for a CSV export or pasted figures.
- `shared/plugin/skills/month-end-prep/GUIDE.md`: the closing offer to build a connection through Zapier was replaced with the same request for a CSV export or pasted figures.
- `shared/plugin/skills/tax-season-organizer/GUIDE.md`: the closing offer to build a connection through Zapier was replaced with the same request for a CSV export or pasted figures.
- `shared/plugin/shared/connector-neutrality.md`: the sentence about reaching unlisted tools through `build-connector` and Zapier was removed; it now names an existing connector, a CSV export or pasted figures.
- `SKILL.md`: a paragraph added at the top that says where the companion guides are.
- `SKILL.md`: one line added at the top that says this copy was modified.
- `LICENSE-UPSTREAM` and `AGENTTASK-CHANGES.md`: added.

## What this copy can no longer do

- It no longer offers to connect an unlisted tool through Zapier.
- Commands such as `/close-month` and `cash-flow-snapshot` are not included.

## AgentTask step (added 2026-12-31)

One section, "AgentTask (optional)", was added to `SKILL.md`, after "Output". With an AgentTask connector in the session, it offers to save the tax packet summary as a note and to create one linked task with one subtask for each of the checklist items, after a search for existing ones and one question to the user. It tells the user that the results can hold personal, legal or financial details. Without a connector the section is skipped. Nothing else was changed or removed for this.
