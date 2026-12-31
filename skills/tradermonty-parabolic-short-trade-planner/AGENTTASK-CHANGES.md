# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/tradermonty/claude-trading-skills
- Source: https://github.com/tradermonty/claude-trading-skills/tree/314ee8b3d4a604d0440cb7c068f694ed18471706/skills/parabolic-short-trade-planner
- Licence: MIT (full text in LICENSE-UPSTREAM)
- Date of changes: 2026-12-31

## What was changed

- The Financial Modeling Prep connection and its key were removed. The scripts read CSV or JSON files from a folder the user supplies (`--data-dir` or `MARKET_DATA_DIR`).
- The live Alpaca data and short-inventory adapters were removed. Intraday bars come from a saved file, and borrow availability must be checked by the user with their broker.
- `SKILL.md`: edited, instructions rewritten for local files.
- `references/broker_capability_matrix.md`: edited, vendor text replaced.
- `references/intraday_trigger_playbook.md`: edited, vendor text replaced.
- `references/short_invalidation_rules.md`: edited, vendor text replaced.
- `references/short_risk_management.md`: edited, vendor text replaced.
- `requirements.txt`: edited, package used only for the web calls removed.
- `scripts/adapters/market_data_adapter.py`: edited, vendor wording or labels replaced.
- `scripts/bar_normalizer.py`: edited, vendor wording or labels replaced.
- `scripts/generate_pre_market_plan.py`: edited, key and web-call code or messages removed or replaced with the file reader.
- `scripts/manual_reasons.py`: edited, vendor wording or labels replaced.
- `scripts/monitor_intraday_trigger.py`: edited, key and web-call code or messages removed or replaced with the file reader.
- `scripts/parabolic_report_generator.py`: edited, vendor wording or labels replaced.
- `scripts/screen_parabolic.py`: edited, key and web-call code or messages removed or replaced with the file reader.
- `scripts/ssr_state_tracker.py`: edited, vendor wording or labels replaced.
- `references/local-data-files.md`: added. Lists the files and columns the scripts read.
- `scripts/_local_compat.py`: added. Maps the original request names to file names. Adapted from the author's client code.
- `scripts/local_data_client.py`: added. Reads the user's files in place of the vendor. Adapted from the author's client code.
- `scripts/local_data_reader.py`: added. Reads the user's files in place of the vendor.
- `references/smoke_test_runbook.md`: removed, because it was written for the vendor connection.
- `references/smoke_universe_diverse.csv`: removed, because it was written for the vendor connection.
- `references/smoke_universe_relaxed.csv`: removed, because it was written for the vendor connection.
- `scripts/_fmp_compat.py`: removed. `scripts/_local_compat.py`, derived from it, replaces it.
- `scripts/adapters/alpaca_inventory_adapter.py`: removed, because it was written for the vendor connection.
- `scripts/adapters/alpaca_market_data_adapter.py`: removed, because it was written for the vendor connection.
- `scripts/check_live_apis.py`: removed, because it was written for the vendor connection.
- `scripts/fmp_client.py`: removed. `scripts/local_data_client.py`, derived from it, reads files instead.
- `scripts/tests/`: left out (51 files), because many of them test the original vendor connection.
- The author's scoring and screening rules were not changed.
- The fallback that downloaded the S&P 500 list from GitHub was removed.
- `SKILL.md`: one line added at the top that says this copy was modified.
- `LICENSE-UPSTREAM` and `AGENTTASK-CHANGES.md`: added.

## What this copy can no longer do

- Download market data from Financial Modeling Prep by itself.
- Scan a wide market unless the user supplies files that cover it.

The edited files were checked by reading them and, for Python, by parsing them. The scripts were not run.
