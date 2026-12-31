# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/agiprolabs/claude-trading-skills
- Source: https://github.com/agiprolabs/claude-trading-skills/tree/981e1d736cdc02bdc1c55c74ec9224e956414706/skills/regime-detection
- Licence: MIT (full text in LICENSE-UPSTREAM)
- Date: 2026-12-31

## What changed

- `SKILL.md`: edited. The script description now says it reads a candle CSV or demo data and lists the columns; the line at the top says the copy was modified.
- `scripts/detect_regime.py`: edited. The Birdeye download, its key and the token and timeframe options were removed; a `--csv` option and a small CSV reader were added. The indicators, the demo and the report are the author's.
- `LICENSE-UPSTREAM`: added. True copy of the author's licence file (`LICENSE.md` in the repository).
- `AGENTTASK-CHANGES.md`: added. This list.

## What this copy can no longer do

- It cannot download prices by itself; you supply a CSV.

## Left as the author wrote it

- `scripts/regime_backtest.py` only runs on synthetic data, as in the original.
