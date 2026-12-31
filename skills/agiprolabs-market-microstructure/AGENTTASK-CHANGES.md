# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/agiprolabs/claude-trading-skills
- Source: https://github.com/agiprolabs/claude-trading-skills/tree/981e1d736cdc02bdc1c55c74ec9224e956414706/skills/market-microstructure
- Licence: MIT (full text in LICENSE-UPSTREAM)
- Date: 2026-12-31

## What changed

- `scripts/trade_flow_analysis.py`: the Birdeye download and key are replaced by a CSV reader. The DexScreener totals (public, no account) and the demo stay; the analysis is unchanged.
- `scripts/volume_profile.py`: the same change for hourly candles; no installed package is needed.
- `SKILL.md`, `references/trade_classification.md`: Birdeye and Helius sections removed; CSV columns described; linked skills marked as separate.
- `references/wash_trading.md`: two vendor mentions replaced by general wording.

## What this copy can no longer do

- It cannot download individual trades or candles by itself; without an export it only has DexScreener totals and the demo.
