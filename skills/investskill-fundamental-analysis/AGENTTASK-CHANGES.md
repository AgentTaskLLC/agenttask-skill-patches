# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/yennanliu/InvestSkill
- Source: https://github.com/yennanliu/InvestSkill/tree/4d61af4ae5545a8fae8a78642c4f1a56ea3a20ec/plugins/us-stock-analysis/skills/fundamental-analysis
- Licence: MIT (the author's licence is in LICENSE-UPSTREAM)
- Date: 2026-12-31

## What was changed

- SKILL.md: added the missing `name` field and rewrote the description, because the original described itself only as an alias.
- SKILL.md: replaced two redirects to a skill that was not in the folder with pointers to `shared/stock-eval.md` and `shared/stock-valuation.md`, and asked for one closing signal block instead of two.
- shared/stock-eval.md: added from the author's `plugins/us-stock-analysis/skills/stock-eval/SKILL.md` at the same revision; one mention of the separate `report-generator` skill was removed.
- shared/stock-valuation.md: added; an unchanged copy of the author's `plugins/us-stock-analysis/skills/stock-valuation/SKILL.md`, which stock-eval uses for the full DCF.

## What this copy can no longer do

- It does not hand its tables to the separate report generator skill. Other skills named in the shared files are not included.
