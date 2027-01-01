# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/datadrivenconstruction/DDC_Skills_for_AI_Agents_in_Construction
- Source: https://github.com/datadrivenconstruction/DDC_Skills_for_AI_Agents_in_Construction/tree/410ed1e71e4a5c6fd231afd0c8d1e586a9f546e8/1_DDC_Toolkit/Field-Operations/daily-report-generator
- Licence: MIT (full text in LICENSE-UPSTREAM)
- Date: 2026-12-31

## What changed

- `SKILL.md`: edited. The OpenWeather request, its key, the weather icons and the made-up fallback weather were removed from the sample code, and the weather step from the n8n example; weather, issues and safety are now values the user supplies, and the report says when they were not supplied (the original filled in zero incidents, a safety talk and no issues); one line of the introduction was reworded; the line at the top says the copy was modified.
- `LICENSE-UPSTREAM`: added. True copy of the author's licence file (`LICENSE` in the repository).
- `NOTICE.md`: added. True copy of the repository's notice file (`NOTICE.md`).
- `AGENTTASK-CHANGES.md`: added. This list.

## What this copy can no longer do

- It no longer looks up the weather.
- It no longer fills in "no incidents", a safety talk or "no issues" when nobody reported them.

## Left as the author wrote it

- The optional examples for Google Sheets, n8n, Google Drive, Telegram and email still need your own accounts. The n8n example sends the report by itself every evening, so add a review step before using it.

## AgentTask step (added 2026-12-31)

One section, "AgentTask (optional)", was added to `SKILL.md`, after "Report Distribution". With an AgentTask connector in the session, it offers to save the daily construction report as a note, after a search for an existing note and one question to the user. It tells the user that the results can hold personal, legal or financial details. Without a connector the section is skipped. Nothing else was changed or removed for this.
