---
name: parabolic-short-trade-planner
description: Screen US equities for parabolic exhaustion patterns and generate conditional pre-market short plans, then evaluate intraday trigger fires from 5-min bars from a file. Phase 1 daily 5-factor scorer (MA extension / acceleration / volume climax / range expansion / liquidity), Phase 2 per-candidate plans for ORL break / first-red 5-min / VWAP fail with explicit borrow / SSR / manual-confirmation gating, Phase 3 one-shot intraday FSM that detects trigger fires and resolves concrete share counts. Covers Phase 1 + Phase 2 + Phase 3.
---

> Modified by AgentTask on 2026-12-31: removed the paid market-data connection; the scripts now read data files you supply. See AGENTTASK-CHANGES.md.

## Overview

Generate Qullamaggie-style Parabolic Short watchlists and conditional
pre-market plans for US equities. The skill never sends orders. It emits
JSON + Markdown that a human reviews against their broker before entry.

Three phases:

- **Phase 1 (`screen_parabolic.py`)**: reads EOD bars + company profile
  from the data folder, applies hard invalidation rules (mode-aware), scores
  survivors on 5 factors (weights 30/25/20/15/10), and assigns A/B/C/D
  grades.
- **Phase 2 (`generate_pre_market_plan.py`)**: takes the Phase 1 JSON,
  filters by `--tradable-min-grade` (default `B`), marks borrow and locate
  as manual checks (`ManualBrokerAdapter`), evaluates SEC Rule 201 SSR
  state from the inherited prior-day close, and renders three trigger
  plans per candidate.
- **Phase 3 (`monitor_intraday_trigger.py`)**: reads the Phase 2 plan,
  reads 5-min bars from a file, walks each plan's FSM
  forward by one step, persists per-plan state, and writes an
  `intraday_monitor` JSON with `state`, `entry_actual`, `stop_actual`,
  and `shares_actual` (when triggered). One-shot — trader runs it
  every 1–5 min via `watch` or cron; replay-deterministic so re-runs
  are byte-identical.

## When to Use

Invoke this skill when the user wants to:

- Build a daily Parabolic Short watchlist from S&P 500 (or a custom CSV).
- Translate a watchlist into pre-market trade plans with explicit
  borrow / SSR / state-cap gating.
- Audit a candidate's blocking vs advisory manual-confirmation reasons
  before placing an order at the broker.

Do NOT invoke for:

- Long-side momentum screening — use vcp-screener or canslim-screener.
- 1-minute / sub-minute intraday signals — Phase 3 evaluates 5-min
  bars only.
- Live order routing — this skill is detection-only by design;
  Phase 3 emits a `triggered` state with concrete entry/stop/share
  count, but the trader fires the order manually.

## Prerequisites

- **Market data folder** (required): CSV or JSON files the user supplies, passed with `--data-dir` or `MARKET_DATA_DIR`. File names and columns are in `references/local-data-files.md`. If the user has no files, ask them to paste or upload the data and write the files for them. Used by the Phase 1 screener.
- **5-minute bars file:** needed for Phase 3, as JSON `{ticker: [bars]}` with `ts_et`, `o`, `h`, `l`, `c`, `v`.
- **Borrow checks:** done by the trader at their broker. Every plan is marked `watch_only` until then.
- **Python:** 3.9+ with `pandas-market-calendars==5.2.2` (see `requirements.txt`).

## Workflow

### Phase 1 — daily screener

1. Confirm the data folder is set (`MARKET_DATA_DIR` or `--data-dir`).
2. Run with the safer-by-default mode:
   ```bash
   python3 skills/parabolic-short-trade-planner/scripts/screen_parabolic.py \
     --mode safe_largecap --as-of 2026-04-30 --output-dir reports/
   ```
3. Inspect `reports/parabolic_short_<date>.md` — the watchlist is grouped
   by grade (A→D).
4. Promote interesting names to Phase 2.

For small-cap blow-offs, switch to `--mode classic_qm` (looser market
cap and ADV floors, higher 5-day ROC threshold).

A single JSON fixture works too: `--dry-run --fixture <path>`.

### Phase 2 — pre-market plan generator

1. The planner marks every candidate as `borrow_inventory_unavailable` /
   `plan_status: watch_only`, because it cannot check borrow. Tell the user to
   check shortability and locate at their broker.
2. Run:
   ```bash
   python3 skills/parabolic-short-trade-planner/scripts/generate_pre_market_plan.py \
     --candidates-json reports/parabolic_short_2026-04-30.json \
     --account-size 100000 --risk-bps 50 --output-dir reports/
   ```
3. Output: `reports/parabolic_short_plan_<date>.json`. Each plan contains
   three entry plans (5min ORL break, first red 5-min, VWAP fail) with
   `entry_hint` / `stop_hint` formula strings (no baked-in shares — the
   trader computes shares at trigger time from the `shares_formula`).

### Phase 3 — intraday trigger monitor

1. Save the session's 5-minute bars to a JSON file. Plans are `watch_only` in this
   copy, so pass `--include-watch-only`.
2. Run once each time the bars file is updated:
   ```bash
   python3 skills/parabolic-short-trade-planner/scripts/monitor_intraday_trigger.py \
     --plans-json reports/parabolic_short_plan_2026-05-05.json \
     --bars-fixture data/intraday_bars.json \
     --include-watch-only \
     --state-dir state/parabolic_short/ \
     --output-dir reports/
   ```
3. Output: `reports/parabolic_short_intraday_<date>.json` lists every
   monitored plan with `state` (`armed` / `triggered` / `invalidated`
   / FSM-specific), bar-derived transition timestamps, and
   `size_recipe_resolved` (concrete `shares_actual`) when triggered.

Phase 3 trigger detection is not an order instruction. Before any manual
short entry, confirm borrow/locate availability, SEC Rule 201 SSR state,
broker short-sale controls, and the broker's current intraday margin or
day-trading controls. FINRA replaced the old pattern-day-trader day-count
and $25,000 minimum-equity requirements with intraday margin standards
effective 2026-06-04, with broker phase-in allowed through 2027-10-20.

Phase 3 is **idempotent**: each run replays the full session bars
from open up to `now_et` (or `--now-et` override), so re-running
during the same minute produces the same state. `prior_state` is
used only for diff/notification display; it never advances the FSM.

### Reviewing a plan before entry

Read three top-level fields per ticker:

- `plan_status`: `actionable` (manual gates can be cleared) or
  `watch_only` (hard blockers — borrow unavailable or SSR active).
- `blocking_manual_reasons`: must all be resolved before pulling the
  trigger.
- `advisory_manual_reasons`: heads-up only, e.g.
  `manual_locate_required` (always set), `warning:too_early_to_short`,
  `warning:recent_earnings_catalyst` (last earnings within
  `--earnings-catalyst-window-days`, default 10 trading days — flag the
  move as event-driven rather than pure technical blow-off).

### Earnings-aware screening

Phase 1 reads the earnings calendar file once per run
and emits two earnings-aware checks:

- `--exclude-earnings-within-days` (default 2 calendar days, forward) —
  hard invalidation when next earnings is within the window. Matches
  the legacy `earnings_blackout_days` semantic.
- `--earnings-catalyst-window-days` (default 10 trading days, backward)
  — soft warning `recent_earnings_catalyst` when last earnings is
  within the window. Routes to Phase 2 as an advisory manual reason
  without forcing `trade_allowed_without_manual: false`.

Per-candidate output exposes `last_earnings_date`, `next_earnings_date`,
`trading_days_since_earnings` (TRADING days), `earnings_within_days`
(CALENDAR days, forward), `earnings_blackout_days` (configured threshold),
and `earnings_in_blackout_window`. The legacy `earnings_within_2d` is
kept for backward compatibility.

Top-level dates: `as_of` is the planning date (Phase 2 contract — never
mutate); `run_date` mirrors it; `market_data_as_of` is the latest bar
date used for technical metrics (differs from `as_of` on weekend runs).

## Exchange Calendar and Replay

Install `requirements.txt` before running the planner. Phase 1 `--as-of` uses
strict `YYYY-MM-DD`, filters bars beyond that ceiling, and counts earnings age
with XNYS sessions. Phase 3 uses actual holidays and early closes; the close
boundary is exclusive. Historical dates are accepted only with Phase 1
`--dry-run` fixture data; the universe and profile files are not point-in-time and
therefore fail closed for a non-current `--as-of`.

## Output Format

Phase 1 JSON: `parabolic_short_<as_of>.json` (schema_version 1.0).
Phase 2 JSON: `parabolic_short_plan_<as_of>.json` (schema_version 1.0).
Phase 3 JSON: `parabolic_short_intraday_<as_of>.json` (schema_version 1.0,
phase = `intraday_monitor`).

Live Phase 1 fails closed and writes no report when the universe is empty,
the earnings calendar fetch fails, returns a non-list body, or contains a row
without a symbol or a parsable date, every symbol lacks usable price bars on
or before the run date, or the `--max-api-calls` budget is spent before any
price fetch. A live report
carries an additive `data_quality` block (`universe_size`,
`symbols_attempted`, `symbols_evaluated`, `price_fetch_failures`). Read a
zero-candidate report together with that block before treating it as "no
setups".

## Resources

- `references/parabolic_short_methodology.md` — Qullamaggie's 3-trigger
  framework and exhaustion signals.
- `references/short_invalidation_rules.md` — mode-aware exclusion rules.
- `references/short_risk_management.md` — Rule 201, ETB vs HTB, locate.
- `references/intraday_trigger_playbook.md` — detail on each trigger
  type, the FSM transitions Phase 3 implements, and same-bar tie-break
  semantics.
- `references/broker_capability_matrix.md` — what each broker exposes
  through its API for short inventory.
