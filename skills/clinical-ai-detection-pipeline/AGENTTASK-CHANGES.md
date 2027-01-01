# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/aizech/clinical-skills
- Source: https://github.com/aizech/clinical-skills/tree/743831b202a38977ed594eb5b1f21032800c41b2/skills/ai-detection-pipeline
- Licence: MIT (full text in LICENSE-UPSTREAM)
- Date: 2026-12-31

## What changed

- `SKILL.md`: code, addresses and key settings for five vendors (Aidoc, Nvidia Clara, Zebra Medical, MaxQ AI, Qure AI) removed. The original gave no source for those addresses.
- `SKILL.md`: added ground rules (no patient data in chat, a radiologist reads every study) and a list of questions for the vendor. The pipeline, PACS filter, worklist, alert, batch and metric sections are the author's; vendor names in them were made general.
- `evals/evals.json`: deleted; it tested the vendor connections.

## What this copy can no longer do

- It cannot send a study to an AI product or fetch results. The hospital's vendor documents are needed for that.

## AgentTask step (added 2026-12-31)

One section, "AgentTask (optional)", was added to `SKILL.md`, after "Troubleshooting". With an AgentTask connector in the session, it offers to save the AI detection integration plan as a note, after a search for an existing note and one question to the user. It tells the user that the results can hold personal, legal or financial details. Without a connector the section is skipped. Nothing else was changed or removed for this.
