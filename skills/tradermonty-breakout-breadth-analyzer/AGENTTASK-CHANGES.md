# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/tradermonty/claude-trading-skills
- Source: https://github.com/tradermonty/claude-trading-skills/tree/314ee8b3d4a604d0440cb7c068f694ed18471706/skills/breakout-breadth-analyzer
- Licence: MIT (full text in LICENSE-UPSTREAM)
- Date of changes: 2026-12-31

## What was changed

- `scripts/fetch_fmp_bars.py`: deleted. Its only job was downloading from Financial Modeling Prep.
- `scripts/breakout_sources.py` and `scripts/analyze_breakout_breadth.py`: the `--fmp` path and its download options were removed. The author's events path and daily-bars path are unchanged.
- `SKILL.md`, `references/methodology.md`, `references/input-schema.md`: text about that path removed.
- `scripts/tests/`: left out, because many tests cover the deleted path.
- `SKILL.md`: one line added at the top that says this copy was modified.
- `LICENSE-UPSTREAM` and `AGENTTASK-CHANGES.md`: added.

## What this copy can no longer do

- Download daily bars or index membership by itself.
- Keep a price cache between runs.

The edited files were checked by reading them and, for Python, by parsing them. The scripts were not run.
