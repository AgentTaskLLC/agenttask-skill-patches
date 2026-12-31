# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/tradermonty/claude-trading-skills
- Source: https://github.com/tradermonty/claude-trading-skills/tree/314ee8b3d4a604d0440cb7c068f694ed18471706/skills/drawdown-circuit-breaker
- Licence: MIT (full text in LICENSE-UPSTREAM)
- Date of changes: 2026-12-31

## What was changed

- `references/thesis.schema.json`: added from `skills/trader-memory-core/schemas/` in the same repository.
- `references/trade-records.md`: added by AgentTask. It shows how to write the records from the user's own closed trades.
- `scripts/check_circuit_breaker.py`: when no records exist, the result now carries a warning and says nothing was evaluated. The decision values and all loss rules are unchanged.
- `SKILL.md` and `references/circuit_breaker_framework.md`: updated to match.
- `scripts/tests/`: left out.
- `SKILL.md`: one line added at the top that says this copy was modified.
- `LICENSE-UPSTREAM` and `AGENTTASK-CHANGES.md`: added.

## What this copy can no longer do

- Nothing was removed. It still needs the user's closed trades to give a meaningful answer.

The edited files were checked by reading them and, for Python, by parsing them. The scripts were not run.
