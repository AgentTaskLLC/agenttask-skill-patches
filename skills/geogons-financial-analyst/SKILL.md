---
name: financial-analysis
description: >
  Comprehensive financial analysis skill for stock research, portfolio review, and opportunity discovery.
  Use this skill when the user wants to: analyze stocks, review a portfolio, scan for new stock ideas,
  get buy/sell ratings, compute support/resistance levels, check insider or Congress trades,
  read news sentiment and analyst ratings, or generate entry/exit price targets.
  Triggers: stock analysis, portfolio review, stock scanner, financial analysis, buy/sell rating,
  price target, technical analysis, sentiment analysis, insider trading, Congress trades, stock ideas,
  swing trade, entry levels, exit levels, support resistance, watchlist, deep dive, stock report.
---

> Modified by AgentTask on 2026-12-31: all market-data services and API keys removed; prices come from a CSV. See AGENTTASK-CHANGES.md.

# Financial Analysis Skill

A rule-based stock analysis method: technical indicators, a 40/30/30 composite score, and entry, target and stop levels. It gives data-driven analysis, not financial advice, and it never places a trade.

## Where the data comes from

No market-data account or API key is used.

| Data | Source |
|---|---|
| Price history (Date, Open, High, Low, Close, Volume) | A CSV the user exports from their broker or a finance site. Daily rows, at least 20; 200 or more for the 200-day average |
| Income statement, balance sheet, cash flow | The company's own filings on SEC EDGAR (public) or its investor pages; annual reports the user supplies |
| Insider trades | Form 4 filings on SEC EDGAR |
| Analyst ratings, earnings dates and surprises, news | Public pages found by web search, or what the user pastes |
| Congress trades, social mentions | Public disclosure pages, or what the user pastes. Skip when there is nothing reliable |

Rules for data:

- Give the source and date of every figure in the report. Never fill a gap with a remembered or guessed number.
- Without a price CSV, do not compute indicators or price levels. Ask for the file, and offer the fundamental part meanwhile.
- Send no holdings, quantities or cost basis in a web search. Search by company or ticker only.
- Name the missing factors. The scoring script counts a missing factor as neutral (5 of 10), which pulls the score to the middle.

## Setup

The scripts need `pandas` and `numpy`; `pandas-ta` is optional (without it, ADX and Stochastic are left out). If they are missing, show the command (`pip install -r requirements.txt`, best in a virtual environment) and run it only after the user says yes.

## Running the scripts

Run this from the skill's own folder, with the user's CSV path:

```python
import pandas as pd
from scripts.technical_analysis import compute_technicals
from scripts.scoring import compute_composite_score
from scripts.entry_exit import compute_entry_exit

df = pd.read_csv("PRICES.csv", parse_dates=["Date"], index_col="Date").sort_index()
ta = compute_technicals(df, "TICKER")
score = compute_composite_score(
    fundamentals={"pe_ratio": None, "pb_ratio": None, "revenue_growth": None, "earnings_growth": None,
                  "profit_margin": None, "debt_to_equity": None, "free_cash_flow": None, "roe": None},
    technicals=ta,
    analyst={},    # strong_buy, buy, hold, sell, strong_sell
    insider={},    # buys_last_50, sells_last_50
    earnings={},   # beat_count, miss_count, surprise_avg (percent)
    news={},       # avg_sentiment (-1 to +1), article_count
)
levels = compute_entry_exit(ta["latest_close"], ta, score["composite_score"])
```

Growth, margin and return figures are fractions (0.12 for 12 %). For `news`, read the articles, judge each from -1 to +1 and average them; say that this is your reading.

The script scores from 0 to 10 and prints its own label. Multiply by 10 for the 0-100 scale below, and use the ratings below in the report.

## Scoring

- Fundamental score (0-100): revenue growth, margins, free cash flow, ratios, peer comparison
- Technical score (0-100): trend, momentum, volatility, position against support and resistance
- Sentiment score (0-100): analysts, insiders, news, and Congress or social data when supplied
- **Composite**: 40 % fundamental + 30 % technical + 30 % sentiment. The user can change the weights.
- Rating: 75-100 = **Buy** · 40-74 = **Hold** · 0-39 = **Trim/Sell**

Present the rating as the result of these rules, not as personal advice.

## Output per ticker

| Field | Description |
|-------|-------------|
| Rating | Buy / Hold / Trim / Sell |
| Composite Score | 0-100 |
| Confidence | Strong / Moderate / Weak (phase alignment, and how many factors had data) |
| Entry 1 (Aggressive) | Current price |
| Entry 2 (Moderate) | Nearest support / Fib 38.2% |
| Entry 3 (Conservative) | Strong support / Fib 61.8% |
| Target 1 (T1) | Nearest resistance / Fib ext 127.2% |
| Target 2 (T2) | Major resistance / Fib ext 161.8% |
| Target 3 (T3) | Full extension / Fib ext 261.8% |
| Stop Loss | Below key support or 1.5× ATR |
| Key Catalysts | Top 3-5 bullish drivers, with sources |
| Key Risks | Top 3-5 bearish risks, with sources |
| Missing data | Factors that had no source |

The table is the author's method; the script picks levels from support, resistance, Fibonacci, pivots and ATR, so report the script's numbers.

## Three Use Cases

### 1. Portfolio Review

**Trigger**: the user gives a PDF, CSV or list of holdings and asks for a review.

1. Read the holdings. Ask for a price CSV per ticker, or start with the largest positions.
2. Collect the figures above for each ticker.
3. Compute technicals, scores and levels.
4. Give the output table per ticker, then one summary: concentration, weakest scores, upcoming earnings.

### 2. Opportunity Scanner

**Trigger**: the user asks for new stock ideas or swing trades. Input: focus (growth, value, income) and holdings to leave out.

1. Search recent public news and filings for companies that fit the focus. List up to 20 candidates and why each is there.
2. Narrow to 5-10 on revenue growth, margins, PE and analyst consensus.
3. Ask for price CSVs of the finalists, then score them.
4. Present two lists, **Portfolio Adds** (longer horizon) and **Swing Trades** (shorter horizon, with a time horizon): ticker, score, rating, entries, targets, stop, risk to reward, catalysts.

### 3. Deep Dive

**Trigger**: the user asks about one stock, or "should I buy X?". 1-10 tickers.

1. **Fundamentals**: company profile, 5-year income statement, quarterly trend, balance sheet, cash flow, key ratios (PE, PB, PS, PEG, EV/EBITDA, ROE, ROA, D/E, FCF yield), five peers, earnings history, next earnings date, dividends.
2. **Technicals** from the CSV: moving averages, RSI, MACD, Bollinger Bands, ADX, Stochastic, volume, pivots, Fibonacci, ATR.
3. **Sentiment**: analyst consensus and targets, Form 4 filings, institutional holders, short interest, news, recent filings.
4. **Scoring and output**: the scores, rating, levels, risk to reward, catalysts and risks. Show a trade setup only where risk to reward is 2:1 or better, and say so when none is.

## Important Notes

- This skill provides data-driven analysis, not financial advice. Always do your own due diligence.
- Public pages can be delayed or wrong. Check key figures against the filing.
- Give timestamps in the time zone of the market analyzed (US Eastern for US stocks).
