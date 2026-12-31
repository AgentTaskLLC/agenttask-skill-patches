# Local data files

Added by AgentTask. This copy of the skill reads market data from a folder you
supply. It does not call a data vendor and needs no vendor account.

Pass the folder with `--data-dir path/to/market-data` or set `MARKET_DATA_DIR`.

## Folder layout

```text
market-data/
  commitment-of-traders-report.csv
  commitment-of-traders-list.csv
```

Each dataset is either one table with a `symbol` column (`quote.csv`) or a folder
with one file per ticker (`quote/AAPL.csv`). CSV and JSON both work. The reader
turns `Ticker`, `Close/Last` and `Adj Close` headers, `$` signs, thousands
separators and `MM/DD/YYYY` dates into the names below.

## Datasets this skill reads

| Dataset | Layout | Columns | Notes |
|---|---|---|---|
| `commitment-of-traders-report` | one table or one file per market | `symbol`, `date`, `name`, `openInterestAll`, `noncommPositionsLongAll`, `noncommPositionsShortAll`, `commPositionsLongAll`, `commPositionsShortAll`, `tradersNoncommLongAll`, `tradersNoncommShortAll`, `pctOfOiNoncommLongAll`, `pctOfOiNoncommShortAll` | Weekly rows, about 3.5 years for the 3-year index. The CFTC publishes the same report for free at cftc.gov; rename its columns to match. |
| `commitment-of-traders-list` | one table | `symbol`, `name` | Only needed to scan every market. `--symbols` and `--core` work without it. |

Add any other columns you have. A column the script needs but cannot find is
reported as missing data, not filled in.

## Where the data can come from

1. Ask the user for an export from their broker, spreadsheet or charting tool.
2. If they have none, ask them to paste the figures, then write the files for them.
3. For a short list of tickers, look figures up with web search and write them to
   the files. Name the page each figure came from in the report, and never fill a
   gap with a guess.

## When a file is missing

The script prints `no file ... in the data folder` with the name it looked for.
That is missing data, not a market result. Say so in the report.
