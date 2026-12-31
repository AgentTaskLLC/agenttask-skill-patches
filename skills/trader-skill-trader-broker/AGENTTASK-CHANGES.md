# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/Jakeschincariol/trader-skill
- Source: https://github.com/Jakeschincariol/trader-skill/tree/5189e79b9a480755a3733ac9713f5353981dbe18/trader-broker
- Licence: MIT (full text in LICENSE-UPSTREAM)
- Date: 2026-12-31

## What changed

- `shared/trader-risk/SKILL.md`, `check.py`, `config.example.json`: copied from the same repository (`trader-risk/` and `trader-budget/`), because no order can become READY without this check and it was not in the folder.
- `SKILL.md`: the first gate now points to the bundled check; added how to start `trader/config.json` and `trader/orders.json` when the sister skills are absent. All three approval gates are unchanged.
- `shared/trader-risk/SKILL.md`: script paths corrected for the new place; the reference to a separate price tool now asks the user for prices.

## What this copy can no longer do

- It does not size a portfolio, screen stocks, fetch prices or report tax lots: those are separate skills by the same author and are not bundled.
- It still sends orders to the user's own broker (Alpaca or Interactive Brokers) after approval. That is the subject of the skill and was not removed.
