# Local data files

Added by AgentTask. This copy of the skill reads market data from a folder you
supply. It does not call a data vendor and needs no vendor account.

Pass the folder with `--data-dir path/to/market-data` or set `MARKET_DATA_DIR`.

## Folder layout

```text
market-data/
  historical-price-eod-full/
    AAPL.csv
    MSFT.csv
  quote.csv
  profile.csv
  income-statement.csv
  institutional-ownership-symbol-positions-summary.csv
  institutional-ownership-extract-analytics-holder.csv
```

Each dataset is either one table with a `symbol` column (`quote.csv`) or a folder
with one file per ticker (`quote/AAPL.csv`). CSV and JSON both work. The reader
turns `Ticker`, `Close/Last` and `Adj Close` headers, `$` signs, thousands
separators and `MM/DD/YYYY` dates into the names below.

## Datasets this skill reads

| Dataset | Layout | Columns | Notes |
|---|---|---|---|
| `quote` | one table or one file per ticker | `symbol`, `price`, `volume`, `avgVolume`, `yearHigh`, `yearLow`, `marketCap`, `changePercentage` | Latest quote. |
| `profile` | one table or one file per ticker | `symbol`, `companyName`, `sector`, `industry`, `marketCap`, `exchange`, `price`, `beta` | Company profile. |
| `historical-price-eod-full` | one file per ticker | `date`, `open`, `high`, `low`, `close`, `volume`; `adjClose` when you have it | Daily bars. Index files may be named `GSPC.csv` for `^GSPC`. |
| `income-statement` | one table or one file per ticker | `symbol`, `date`, `revenue`, `netIncome`, `eps`, `epsDiluted`, `operatingIncome`, `weightedAverageShsOutDil` | Annual rows, newest first. Quarterly rows go in `income-statement-quarter`. |
| `institutional-ownership-symbol-positions-summary` | one table or one file per ticker | `symbol`, `date` (quarter end), `investorsHolding`, `investorsHoldingChange`, `ownershipPercent`, `ownershipPercentChange`, `newPositions`, `increasedPositions`, `reducedPositions`, `closedPositions`, `numberOf13Fshares`, `totalInvested` | 13F totals per ticker and quarter. Include the quarter you analyse and the ones before it. |
| `institutional-ownership-extract-analytics-holder` | one table or one file per ticker | `symbol`, `date` (quarter end), `investorName`, `sharesNumber`, `changeInSharesNumber`, `ownership` | Largest holders. Optional. |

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
