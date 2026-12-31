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
  company-screener.csv
  quote.csv
  profile.csv
  analyst-estimates.csv
  income-statement.csv
  balance-sheet-statement.csv
  cash-flow-statement.csv
  key-metrics-ttm.csv
  ratios-ttm.csv
  stock-peers.csv
```

Each dataset is either one table with a `symbol` column (`quote.csv`) or a folder
with one file per ticker (`quote/AAPL.csv`). CSV and JSON both work. The reader
turns `Ticker`, `Close/Last` and `Adj Close` headers, `$` signs, thousands
separators and `MM/DD/YYYY` dates into the names below.

## Datasets this skill reads

| Dataset | Layout | Columns | Notes |
|---|---|---|---|
| `company-screener` | one table | `symbol`, `companyName`, `marketCap`, `price`, `volume`, `sector`, `industry`, `exchangeShortName`, `isEtf`, `isFund`, `isActivelyTrading`, `lastAnnualDividend` | The stock universe. The reader applies the script's market-cap, price, volume, sector and exchange filters to these rows. |
| `quote` | one table or one file per ticker | `symbol`, `price`, `volume`, `avgVolume`, `yearHigh`, `yearLow`, `marketCap`, `changePercentage` | Latest quote. |
| `profile` | one table or one file per ticker | `symbol`, `companyName`, `sector`, `industry`, `marketCap`, `exchange`, `price`, `beta` | Company profile. |
| `historical-price-eod-full` | one file per ticker | `date`, `open`, `high`, `low`, `close`, `volume`; `adjClose` when you have it | Daily bars. Index files may be named `GSPC.csv` for `^GSPC`. |
| `analyst-estimates` | one table or one file per ticker | `symbol`, `date`, `epsAvg`, `epsLow`, `epsHigh`, `revenueAvg`, `numAnalystsEps` | Annual forward estimates. Quarterly rows go in `analyst-estimates-quarter`. |
| `income-statement` | one table or one file per ticker | `symbol`, `date`, `revenue`, `netIncome`, `eps`, `epsDiluted`, `operatingIncome`, `weightedAverageShsOutDil` | Annual rows, newest first. Quarterly rows go in `income-statement-quarter`. |
| `balance-sheet-statement` | one table or one file per ticker | `symbol`, `date`, `totalDebt`, `totalStockholdersEquity`, `totalCurrentAssets`, `totalCurrentLiabilities`, `cashAndCashEquivalents` | Annual rows. Quarterly rows go in `balance-sheet-statement-quarter`. |
| `cash-flow-statement` | one table or one file per ticker | `symbol`, `date`, `operatingCashFlow`, `capitalExpenditure`, `freeCashFlow`, `netDividendsPaid` | Annual rows. Quarterly rows go in `cash-flow-statement-quarter`. |
| `key-metrics-ttm` | one table or one file per ticker | `symbol` and the trailing-twelve-month metrics you have | Optional. |
| `ratios-ttm` | one table or one file per ticker | `symbol` and the trailing-twelve-month ratios you have | Optional. |
| `stock-peers` | one table or one file per ticker | `symbol`, `peersList` | JSON only, because `peersList` is a list. Optional. |

Add any other columns you have. A column the script needs but cannot find is
reported as missing data, not filled in.

Two optional extras: put `profile-bulk` rows in `profile-bulk.csv`, and bulk rows named in the `bulk_endpoints` config block in files with the same names. Without them the pipeline reads one ticker at a time.

## Where the data can come from

1. Ask the user for an export from their broker, spreadsheet or charting tool.
2. If they have none, ask them to paste the figures, then write the files for them.
3. For a short list of tickers, look figures up with web search and write them to
   the files. Name the page each figure came from in the report, and never fill a
   gap with a guess.

## When a file is missing

The script prints `no file ... in the data folder` with the name it looked for.
That is missing data, not a market result. Say so in the report.
