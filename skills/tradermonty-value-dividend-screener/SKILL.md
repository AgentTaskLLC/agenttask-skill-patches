---
name: value-dividend-screener
description: Screen US stocks for high-quality dividend opportunities combining value characteristics (P/E ratio under 20, P/B ratio under 2), attractive yields (3% or higher), and consistent growth (dividend/revenue/EPS trending up over 3 years). Supports two-stage screening starting from a ticker list followed by local data files for detailed analysis. Use when user requests dividend stock screening, income portfolio ideas, or quality value stocks with strong fundamentals.
---

> Modified by AgentTask on 2026-12-31: removed the paid market-data connection; the scripts now read data files you supply. See AGENTTASK-CHANGES.md.

# Value Dividend Screener

## Overview

This skill identifies high-quality dividend stocks that combine value characteristics, attractive income generation, and consistent growth using a **two-stage screening approach**:

1. **Ticker list (optional, recommended)**: tickers the user exports from any stock screener
2. **User-supplied data files**: Detailed fundamental analysis of candidates

Screen US equities based on quantitative criteria including valuation ratios, dividend metrics, financial health, and profitability. Generate comprehensive reports ranking stocks by composite quality scores with detailed fundamental analysis.

Starting from a ticker list keeps the number of data files small. Without one the script reads the `company-screener` file.

## When to Use

Invoke this skill when the user requests:
- "Find high-quality dividend stocks"
- "Screen for value dividend opportunities"
- "Show me stocks with strong dividend growth"
- "Find income stocks trading at reasonable valuations"
- "Screen for sustainable high-yield stocks"
- Any request combining dividend yield, valuation metrics, and fundamental analysis

## Prerequisites

- **Market data folder** (required): CSV or JSON files the user supplies, passed with `--data-dir` or `MARKET_DATA_DIR`. File names and columns are in `references/local-data-files.md`. If the user has no files, ask them to paste or upload the data and write the files for them.
- **Ticker list:** optional CSV or text file passed with `--symbols-file`.
- **Python:** 3.9+, standard library only.

## Price-history quality

RSI screening needs at least 20 returned closing-price observations. Every close
in that history must be numeric, finite and positive. A candidate with missing
or invalid closes is skipped with `RSI unavailable` on stderr; valid candidates
continue. The full chronology and raw-close price basis are preserved. This
exclusion means the candidate could not be evaluated, not that it passed or
failed the oversold test.

## Workflow

### Step 1: Check the Data Folder

Use `MARKET_DATA_DIR` when it is set, or ask the user for the folder. If there is none, follow "Where the data can come from" in `references/local-data-files.md`.

### Step 2: Execute Screening Script

Run the screening script with appropriate parameters:

By default, results are saved to `reports/dividend_screener_results.json` under
the current working directory. Use `--output` to choose a different path.

#### **From a Ticker List (RECOMMENDED)**

Ask the user to export tickers from any screener with these filters: mid-cap or larger, US, dividend yield 3%+, 3-year dividend growth 5%+, positive 3-year EPS and sales growth, P/E under 20, P/B under 2.

```bash
python3 scripts/screen_dividend_stocks.py --data-dir path/to/market-data --symbols-file my_screen.csv
```

Add `--top 50` to return more stocks or `--output /path/to/results.json` to change the output file.

**Script behavior:**
1. Detailed analysis of each ticker:
   - Dividend growth rate calculation (3-year CAGR)
   - Revenue and EPS trend analysis
   - Dividend sustainability assessment (payout ratios, FCF coverage)
   - Financial health metrics (debt-to-equity, current ratio)
   - Quality scoring (ROE, profit margins)
2. Composite scoring and ranking
3. Output top N stocks to JSON file

#### **From the Universe File**

```bash
python3 scripts/screen_dividend_stocks.py --data-dir path/to/market-data
```

The script filters the `company-screener` file (dividend yield >=3.0%, P/E <=20, P/B <=2), then runs the same analysis.

### Step 3: Parse and Analyze Results

Read the generated JSON file:

```python
import json

with open('reports/dividend_screener_results.json', 'r') as f:
    data = json.load(f)

metadata = data['metadata']
stocks = data['stocks']
```

**Key data points per stock:**
- Basic info: `symbol`, `company_name`, `sector`, `market_cap`, `price`
- Valuation: `dividend_yield`, `pe_ratio`, `pb_ratio`
- Growth metrics: `dividend_cagr_3y`, `revenue_cagr_3y`, `eps_cagr_3y`
- Sustainability: `payout_ratio`, `fcf_payout_ratio`, `fcf_amount`, `fcf_status`, `fcf_coverage_status`, `sustainability_basis`, `dividend_sustainable`, `sustainability_bonus`, `sustainability_note`
- Financial health: `debt_to_equity`, `current_ratio`, `financially_healthy`
- Quality: `roe`, `profit_margin`, `quality_score`
- Overall ranking: `composite_score`

### Step 4: Generate Markdown Report

Create structured markdown report for user with following sections:

#### Report Structure

Read `references/report_template.md` for the full markdown report template.

In the human report, keep observed FCF and dividend coverage separate. Negative FCF means an observed shortfall; zero FCF means no cash coverage; `MISSING_DATA` means the source fields were unavailable. None proves a future dividend cut. `AT_LIMIT` means FCF equals dividends with no buffer and earns no bonus. For confirmed REITs, use FFO as the decision basis and show FCF status as context even when it is negative; do not apply FFO treatment to a company solely because its sector is Real Estate. Copy `sustainability_note` into the explanation rather than replacing an unknown status with a sustainability claim.

### Step 5: Provide Context and Methodology

Reference screening methodology when explaining results:

**Key concepts to explain:**
- Why these specific thresholds (3.5% yield, P/E 20, P/B 2)
- Importance of dividend growth vs. static high yield
- How composite score balances value, growth, and quality
- Dividend sustainability vs. dividend trap distinction
- Financial health metrics significance

Load `references/screening_methodology.md` to provide detailed explanations of:
- Phase 1: Initial quantitative filters
- Phase 2: Growth quality filters
- Phase 3: Sustainability and quality analysis
- Composite scoring system
- Investment philosophy and limitations

### Step 6: Answer Follow-up Questions

Read `references/follow_up_questions.md` for answers to common follow-up questions.

## Resources

Read `references/resource_descriptions.md` for the description of the screening script and of each reference file.

## Advanced Usage

Read `references/advanced_usage.md` to customize criteria, screen a sector, exclude REITs and financials or export CSV.

## Troubleshooting

### "ERROR: market data folder required"
**Solution:** Set environment variable or provide via command-line
```bash
export MARKET_DATA_DIR=path/to/market-data
# OR
python3 scripts/screen_dividend_stocks.py --data-dir path/to/market-data
```


### "No stocks found matching all criteria"
**Solution:** Criteria may be too restrictive
- Relax P/E threshold (increase from 20)
- Lower dividend yield requirement (decrease from 3.5%)
- Reduce dividend growth requirement (decrease from 5%)
- Check market conditions (bear markets may have fewer qualifiers)

A run with no stocks prints one `ZERO_RESULT_REASON=<code>` line to stderr. Exit 0 with
`all_candidates_rejected` means every candidate was evaluated and rejected by the criteria (a quiet
day; no output file is written). Exit 1 means a data failure ended the run empty:
`universe_fetch_failed`, `universe_empty`, `universe_missing_required_field:<symbol|price|lastAnnualDividend>`
(file-only mode) or `incomplete_evaluation` (some candidate never reached an explicit threshold
rejection: a missing or wrongly shaped file, or a ticker without a usable quote).


## Version History

- **v1.1** (November 2025): Added two-stage screening
- **v1.0** (November 2025): Initial release with comprehensive multi-phase screening


## Data files

The scripts read the user's files through `scripts/local_data_client.py` and
`scripts/local_data_reader.py`. They make no network request and need no key.
Calculations and output formats are unchanged. A missing file is reported as
missing data.

## Regular dividend eligibility and annual basis

Exclude explicitly special, supplemental, one-time and extra payments identified by label/frequency; do not infer specials from a large ordinary raise. Ignore future ex-dates before consuming amounts. Missing, boolean, nonnumeric, non-finite or non-positive eligible regular amounts make the analysis unavailable rather than silently becoming zero. Provider completeness, split/FX adjustment and unlabelled special detection are not certified here.

For growth and the yield numerator, group the latest N regular payments at a stable supported cadence (12 monthly, 4 quarterly, 2 semiannual or 1 annual) into equal payment-year buckets. Require enough full buckets for the requested CAGR. Infer cadence only from ex-date intervals, within distinct +/-20% median-gap bands; per-row provider `frequency` labels never veto an interval-supported cadence because they are inconsistent (a normal quarterly payment can be tagged `Irregular`). Require individual gaps within 0.5..1.5 nominal intervals and matched payments N places apart within 365.25 +/-31 days. For semiannual payers only, allow a matched-year spacing outside that band when the selected window covers exactly the requested consecutive calendar years with exactly two regular payments per year across the supplied history, and every selected row explicitly identifies a semiannual frequency. Keep the individual-gap and freshness checks; absent or conflicting frequency evidence does not qualify for this exception. Reject unsupported cadences, duplicate regular dates, missing-payment gaps and stale last payments (one interval plus min(31 days, half an interval)). If that check fails and recent rows contain `Irregular`-labelled payments, retry once without them (treated as supplementals) and report `dividend_supplementals_excluded`; if the retry also fails the analysis stays unavailable. This retains current ordinary raises without fixed 365-day boundary artifacts. These supported bounds are not proof of data completeness. The separate stability score uses regular cash in available completed calendar years, with streaks broken at year gaps.

Read `annual_dividend_basis` in result rows and JSON metadata (`regular_payment_year`). The value CLI also prints the basis; this is a latest regular-payment year, not a literal fixed-day TTM or a forward dividend.
