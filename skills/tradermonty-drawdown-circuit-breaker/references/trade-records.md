# Trade records this skill reads

Added by AgentTask. The original skill reads files written by the author's
separate `trader-memory-core` skill. This page lets a user build the same files
from their own trade history. The full schema is `thesis.schema.json`.

Write one YAML file per trade in `state/theses/`, named `th_*.yaml`. Every
realized result goes in `status_history` with its date and `realized_pnl` in
dollars. Losses are negative.

```yaml
thesis_id: th_abcd_pvt_20261201_0a1b
ticker: ABCD
created_at: "2026-12-01T09:35:00-05:00"
updated_at: "2026-12-04T15:30:00-05:00"
thesis_type: pivot_breakout
thesis_statement: Example record only.
origin: {skill: manual, output_file: broker-export.csv}
status: CLOSED
status_history:
  - {status: ACTIVE, at: "2026-12-01T09:35:00-05:00", reason: entry}
  - {status: CLOSED, at: "2026-12-04T15:30:00-05:00", reason: stop hit, realized_pnl: -250.0}
outcome: {pnl_dollars: -250.0}
```

1. Ask the user for a broker export or a list of closed trades: ticker, entry
   date, exit date and realized profit or loss.
2. Write one file per trade with the user's numbers. Do not estimate a missing
   result; ask for it.
3. Tell the user which dates the records cover before giving the decision.
