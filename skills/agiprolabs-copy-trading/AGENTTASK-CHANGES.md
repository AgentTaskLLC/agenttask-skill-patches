# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/agiprolabs/claude-trading-skills
- Source: https://github.com/agiprolabs/claude-trading-skills/tree/981e1d736cdc02bdc1c55c74ec9224e956414706/skills/copy-trading
- Licence: MIT (full text in LICENSE-UPSTREAM)
- Date: 2026-12-31

## What changed

- `scripts/evaluate_wallet.py`: the SolanaTracker download is replaced by reading a local JSON export; the scoring is unchanged and needs no installed package.
- `scripts/monitor_wallet.py`: Helius calls and key removed; it uses the public Solana RPC only.
- `references/wallet_discovery.md`: vendor endpoints and code removed; wallets come from the user or public pages.
- `references/execution_strategy.md`: the Helius connection option removed; the user approves each trade.
- `SKILL.md`: the same removals, a rule to ask before every trade, and a note that the linked skills are separate.

## What this copy can no longer do

- It cannot find top wallets or download a wallet's profit history by itself.
- The live monitor reports that a swap happened and on which exchange, but not the token, side or size.
