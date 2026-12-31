# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/aizech/clinical-skills
- Source: https://github.com/aizech/clinical-skills/tree/743831b202a38977ed594eb5b1f21032800c41b2/skills/ai-report-assist
- Licence: MIT (full text in LICENSE-UPSTREAM)
- Date: 2026-12-31

## What changed

- `SKILL.md`: code, addresses and key settings for three vendors (RadAI, Abba, DeepRad) removed, and the platform list with them. The original gave no source for those addresses.
- `SKILL.md`: added a drafting procedure done by the assistant from de-identified text, with the author's templates and finding format, and ground rules on patient data and review.
- `SKILL.md`: the setting that accepted normal reports without review is now off; studies are not submitted automatically.
- `evals/evals.json`: deleted; it tested the vendor connections.

## What this copy can no longer do

- It cannot transcribe audio, read images or connect to a reporting product.
