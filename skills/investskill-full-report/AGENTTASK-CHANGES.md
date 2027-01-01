# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/yennanliu/InvestSkill
- Source: https://github.com/yennanliu/InvestSkill/tree/4d61af4ae5545a8fae8a78642c4f1a56ea3a20ec/plugins/us-stock-analysis/skills/full-report
- Licence: MIT (the author's licence is in LICENSE-UPSTREAM)
- Date: 2026-12-31

## What was changed

- SKILL.md: added the missing `name` field.
- SKILL.md: added a section that says where the modules are and which other skills by the author are not included.
- SKILL.md: two lines that sent an ETF to a skill that is not included now tell the user that this report does not fit an ETF.
- shared/: added the 25 modules the report runs, copied from the author's `plugins/us-stock-analysis/skills/<module>/SKILL.md` at the same revision: stock-eval, stock-valuation, insider-trading, technical-analysis, bear-case, competitor-analysis, financial-report-analyst, earnings-call-analysis, institutional-ownership, catalyst-calendar, 10k-digest, industry-map, dividend-analysis, earnings-preview, sector-analysis, short-interest, options-analysis, economics-analysis, forensic-accounting, credit-check, position-ladder, chart-master, fact-check, result-validator, thesis-tracker. They are unchanged, except that one mention of the separate `report-generator` skill was removed from stock-eval.md.
- Not changed, for your information: the finished HTML report loads the Chart.js library from a public CDN when it is opened.

## What this copy can no longer do

- It cannot hand work to the author's other skills listed in SKILL.md (ETF, portfolio, tax, screening and similar).

## AgentTask step (added 2026-12-31)

One section, "AgentTask (optional)", was added to `SKILL.md`, after "Output Format". With an AgentTask connector in the session, it offers to save the investment thesis and score card as a note, after a search for an existing note and one question to the user. Without a connector the section is skipped. Nothing else was changed or removed for this.
