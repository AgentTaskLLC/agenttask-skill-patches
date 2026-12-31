# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/agiprolabs/claude-trading-skills
- Source: https://github.com/agiprolabs/claude-trading-skills/tree/981e1d736cdc02bdc1c55c74ec9224e956414706/skills/mean-reversion
- Licence: MIT (full text in LICENSE-UPSTREAM)
- Date: 2026-12-31

## What changed

- `SKILL.md`: edited. The Quick Start example with a Birdeye key became an example with a price CSV, and the CSV columns are described; the line at the top says the copy was modified.
- `scripts/mean_reversion_test.py`: edited. The Birdeye download, its key, the token setting and the candle interval option were removed; a `--csv` option and a small CSV reader were added. The statistics, the demo and the report are the author's.
- `scripts/pairs_scanner.py`: edited. One printed hint that named Birdeye and DexScreener now points to a CSV export. No change to what it computes.
- `LICENSE-UPSTREAM`: added. True copy of the author's licence file (`LICENSE.md` in the repository).
- `AGENTTASK-CHANGES.md`: added. This list.

## What this copy can no longer do

- It cannot download prices by itself; you supply a CSV.

## Left as the author wrote it

- `scripts/pairs_scanner.py` only runs on synthetic demo data, as in the original.
