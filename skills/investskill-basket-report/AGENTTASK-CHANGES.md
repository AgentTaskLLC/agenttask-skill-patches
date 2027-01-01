# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/yennanliu/InvestSkill
- Source: https://github.com/yennanliu/InvestSkill/tree/4d61af4ae5545a8fae8a78642c4f1a56ea3a20ec/plugins/us-stock-analysis/skills/basket-report
- Licence: MIT (full text in LICENSE-UPSTREAM)
- Date of changes: 2026-12-31

## What was changed

- `modules/`: added the instructions of the 38 other skills in the same plugin, one file each. The text is unchanged. Files: `10k-digest.md`, `bear-case.md`, `catalyst-calendar.md`, `chart-master.md`, `compare.md`, `competitor-analysis.md`, `credit-check.md`, `dcf-valuation.md`, `dividend-analysis.md`, `earnings-call-analysis.md`, `earnings-preview.md`, `economics-analysis.md`, `etf-analysis.md`, `fact-check.md`, `financial-report-analyst.md`, `forensic-accounting.md`, `full-report.md`, `fundamental-analysis.md`, `industry-map.md`, `insider-trading.md`, `institutional-ownership.md`, `learning-coach.md`, `options-analysis.md`, `portfolio-review.md`, `position-ladder.md`, `report-generator.md`, `research-bundle.md`, `result-validator.md`, `risk-stress-test.md`, `sector-analysis.md`, `short-interest.md`, `stock-eval.md`, `stock-screener.md`, `stock-valuation.md`, `tax-lens.md`, `technical-analysis.md`, `thesis-tracker.md`, `trade-postmortem.md`.
- `SKILL.md`: `name` added to the front matter, and a short note on where the modules are.
- `SKILL.md`: one line added at the top that says this copy was modified.
- `LICENSE-UPSTREAM` and `AGENTTASK-CHANGES.md`: added.

## What this copy can no longer do

- Nothing was removed. The optional chart pages described in some modules still load Chart.js and fonts from public hosts when opened in a browser.

The edited files were checked by reading them and, for Python, by parsing them. The scripts were not run.

## AgentTask step (added 2026-12-31)

One section, "AgentTask (optional)", was added to `SKILL.md`, after "Standard Signal Output". With an AgentTask connector in the session, it offers to save the basket report as a note, after a search for an existing note and one question to the user. It tells the user that the results can hold personal, legal or financial details. Without a connector the section is skipped. Nothing else was changed or removed for this.
