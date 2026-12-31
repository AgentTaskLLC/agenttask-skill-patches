# Offline Snapshot Input (`--input-dir`)

`ftd_detector.py` reads price data from files. Save the daily bars first, from
any source the user already has: a broker or charting export, a spreadsheet, or
figures the user pastes.

## Directory layout

`<SYMBOL>` is the exact index symbol, caret included (`^GSPC`, `^IXIC`, `QQQ`).

```
<input-dir>/
  history/^GSPC.csv      # required
  history/^IXIC.csv      # Nasdaq Composite (or history/QQQ.csv with --nasdaq-symbol QQQ)
  quote/^GSPC.json       # optional; without it the latest close is the current price
  quote/^IXIC.json       # optional
```

A history file is either CSV or JSON, never both for one symbol.

### History CSV (preferred: smallest to write)

```
date,open,high,low,close,volume
2026-12-04,7351.69,7372.14,7269.2,7297.07,4973020000
2026-12-03,7356.76,7421.78,7345.47,7405.98,5473540000
```

- Required columns: `date` (YYYY-MM-DD), `close`. The FTD model also reads
  `low` and `volume` on every replayed bar; `open` and `high` are used by some
  checks. Write all six.
- Optional numeric columns kept as-is: `adjClose`, `change`, `changePercent`, `vwap`.
- An optional `symbol` column is allowed. If any row names another symbol
  (BRK-B and BRK.B count as the same), the file is ignored like a JSON file for
  another symbol. A blank cell counts as the file's own symbol.
- Rows may be newest-first or oldest-first; the client sorts them.
- Copy values exactly as the source gives them. Do not round.

### History JSON

A JSON list also works: `[{"symbol": "^GSPC", "date": ..., "open": ..., ...}, ...]`,
or an object `{"symbol": ..., "historical": [...]}`. Rows for another symbol are ignored.

### Quote JSON

A list (`[{"symbol": "^GSPC", "price": ...}]`) or a single object. Only `price`
is read, and it must be a positive finite number. Delete the quote file to use
the latest close instead.

## Validation

| Problem in a file | Result |
|-------------------|--------|
| File missing | S&P 500 missing stops the run; Nasdaq missing runs S&P-only |
| Blank cell or JSON `null` | Field stays missing (never 0); the skill's data-gap handling reports it |
| Value not a finite number, date not YYYY-MM-DD, invalid JSON, a JSON row that is not an object, a CSV row with more cells than columns, a repeated CSV column, a quote entry that is not an object | Exit 1 naming the file and line |
| Two different bars for one date | Exit 1 naming the date |
| Quote file present but `price` unusable | Exit 1 naming the file and `price` (no fallback, no report) |
| Same bar twice | Collapsed to one |
| CSV and JSON for one symbol | Exit 1 (ambiguous) |

The console prints each symbol's latest bar date and warns when it is more
than 4 days old, and notes when a file has fewer than 500
sessions. The JSON report records the source under
`metadata.data_source` (`mode: offline_snapshot`, files read, latest bar per
symbol); the Markdown header shows "Data source: Offline snapshot".

## How many sessions

A full replay uses 500 sessions. A shorter file is accepted, but the replay
then starts later and cycles older than the file are not seen. Include at
least the whole current correction and its preceding high plus 60 sessions
(the minimum clean replay). One year (about 250 sessions) covers most cases.
