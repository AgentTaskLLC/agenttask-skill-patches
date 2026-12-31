# AgentTask changes

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/geogons/skill-financial-analyst
- Source: https://github.com/geogons/skill-financial-analyst/tree/9e2bec346926361a96f43eb3afbc90cb30043c33
- Commit: 9e2bec346926
- Licence: MIT (see LICENSE-UPSTREAM)
- Date: 2026-12-31

## What was changed

- Deleted `scripts/api_config.py`, `api_caller.py`, `data_fetchers.py`, `data_cache.py`, `usage_tracker.py`, `macro_calendar.py`, `rss_feeds.py`, `sector_rotation.py` and the three `run_*.py` scripts: they exist to call data services (Finnhub, Alpha Vantage, FMP, Polygon, Alpaca, Mboum, Seeking Alpha through RapidAPI, Quiver, ApeWisdom, StockTwits, TradingView, Yahoo through yfinance).
- Deleted `setup.sh`, `QUICKSTART.md`, `references/api_setup_guide.md`, `.gitignore` and `tests/`: key setup and tests of the removed scripts.
- `scripts/technical_analysis.py`, `scripts/scoring.py`: only comments and source labels changed; the calculations are the author's.
- `SKILL.md`: rewritten around a price CSV, public filings and web reading. The scoring weights, rating bands, output table and three use cases are kept.
- `SKILL.md`: package installation now needs a yes and no longer uses `--break-system-packages`.
- `README.md` and `requirements.txt` shortened to match.

## What this copy can no longer do

- No automatic price download, so indicators need a CSV from the user.
- No automatic Congress, Reddit, StockTwits or options data, no sector rotation modifier and no usage reports.
