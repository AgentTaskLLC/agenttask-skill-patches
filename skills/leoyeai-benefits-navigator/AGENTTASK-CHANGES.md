# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/LeoYeAI/openclaw-master-skills
- Source: https://github.com/LeoYeAI/openclaw-master-skills/tree/510a0744aebe2e40e8a6a5fb606a3965b5b929fe/skills/benefits-navigator
- Licence: MIT (full text in LICENSE-UPSTREAM)
- Date: 2026-12-31

## What changed

- `SKILL.md`: added "Check the current figures first": the assistant looks up this year's figures on the official page before giving any answer on eligibility.
- `SKILL.md`: the SNAP limit for a family of four said $2,266 a month, which contradicts the file's own table; now $40,560 a year (about $3,380 a month) on the 2024 table.
- `SKILL.md`: the poverty level table and the SNAP, Medicaid, unemployment, SSI, Lifeline and Child Tax Credit amounts are labelled as 2024 or older figures.

## What this copy can no longer do

- It no longer presents the built-in amounts as current. Without web access it can only explain the programs and point to official pages.

## AgentTask step (added 2026-12-31)

One section, "AgentTask (optional)", was added to `SKILL.md`, after "Step 3: Application Support and Follow-Up". With an AgentTask connector in the session, it offers to create one task for the applications tracker with one subtask for each of the programs to apply for, after a search for an existing task and one question to the user. It tells the user that the results can hold personal, legal or financial details. Without a connector the section is skipped. Nothing else was changed or removed for this.
