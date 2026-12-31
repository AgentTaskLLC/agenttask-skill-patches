# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/tradermonty/claude-trading-skills
- Source: https://github.com/tradermonty/claude-trading-skills/tree/314ee8b3d4a604d0440cb7c068f694ed18471706/skills/market-top-detector
- Licence: MIT (full text in LICENSE-UPSTREAM)
- Date of changes: 2026-12-31

## What was changed

- The Financial Modeling Prep connection and its key were removed. The scripts read CSV or JSON files from a folder the user supplies (`--data-dir` or `MARKET_DATA_DIR`).
- Kept: the author's optional `yfinance` fallback and public breadth CSV. Neither needs an account or sends user content.
- `SKILL.md`: edited, instructions rewritten for local files.
- `requirements.txt`: edited, one comment reworded. `requests` stays, because the breadth CSV download uses it.
- `scripts/breadth_csv_client.py`: edited, vendor wording or labels replaced.
- `scripts/calculators/index_technical_calculator.py`: edited, vendor wording or labels replaced.
- `scripts/calculators/leading_stock_calculator.py`: edited, vendor wording or labels replaced.
- `scripts/calculators/sentiment_calculator.py`: edited, vendor wording or labels replaced.
- `scripts/market_top_detector.py`: edited, key and web-call code or messages removed or replaced with the file reader.
- `references/local-data-files.md`: added. Lists the files and columns the scripts read.
- `scripts/local_data_client.py`: added. Reads the user's files in place of the vendor. Adapted from the author's client code.
- `scripts/local_data_reader.py`: added. Reads the user's files in place of the vendor.
- `scripts/fmp_client.py`: removed. `scripts/local_data_client.py`, derived from it, reads files instead.
- `scripts/tests/`: left out (24 files), because many of them test the original vendor connection.
- The author's scoring and screening rules were not changed.
- `SKILL.md`: one line added at the top that says this copy was modified.
- `LICENSE-UPSTREAM` and `AGENTTASK-CHANGES.md`: added.

## What this copy can no longer do

- Download market data from Financial Modeling Prep by itself.
- Scan a wide market unless the user supplies files that cover it.

The edited files were checked by reading them and, for Python, by parsing them. The scripts were not run.
