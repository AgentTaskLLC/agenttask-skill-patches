---
name: research-bundle
description: "Research one US stock in five phases (business, valuation, market signals, technical setup, risk) and combine them into one weighted score and investment thesis."
---

> Modified by AgentTask on 2026-12-31: the redirect to another skill was removed and the five phases are done on this page. See AGENTTASK-CHANGES.md.

# Research Bundle

Work through the five phases below for one ticker in a single pass, score each phase 0–10, combine the scores with the weights, and write the thesis. Names in brackets after each phase are the author's separate skills; they are not needed here, so apply the methods listed under the phase yourself.

Get current figures by web search, from SEC EDGAR, or ask the user to paste them. State the source and date of each figure. If a figure cannot be found, say so and mark that phase "not assessed" and re-weight the rest; do not fill it from memory.

---

## Composite Scoring Weights (Quick Reference)

```
Component                Weight    Sub-Score (0-10)
─────────────────────────────────────────────────────
Business Quality          25%      [competitor + fundamental]
Valuation                 25%      [DCF + relative valuation]
Market Signals            20%      [insider + institutional + earnings]
Technical Setup           15%      [technical analysis timing]
Risk Profile              15%      [short interest + options signals]
─────────────────────────────────────────────────────
COMPOSITE SCORE          100%      X.X / 10

8.0–10.0  → Strong Buy   |  6.5–7.9  → Buy
5.0–6.4   → Hold/Watch   |  3.5–4.9  → Underweight
0.0–3.4   → Sell/Avoid
```

---

## 5-Phase Research Framework

**Phase 1 — Business Foundation** (competitor-analysis, sector-analysis)
Assess economic moat width (Wide/Narrow/None), Porter's Five Forces, market share trajectory, and sector rotation positioning. Score: business quality 0–10.

**Phase 2 — Valuation** (dcf-valuation, stock-valuation)
DCF intrinsic value across 3 scenarios + comparable company multiples (EV/EBITDA, P/E, P/S). Probability-weighted composite IV. Upside/downside to fair value.

**Phase 3 — Market Signals** (insider-trading, institutional-ownership, earnings-call-analysis)
Net insider sentiment (Form 4 last 90 days), institutional accumulation/distribution (13F delta), management tone and guidance delta from last earnings call.

**Phase 4 — Technical Setup** (technical-analysis)
MA stack (30/60/90/200/365d), RSI, MACD, Ichimoku, multi-timeframe confluence. Entry price, target, stop-loss, R:R ratio. Timing signal for position entry.

**Phase 5 — Risk & Options** (short-interest, options-analysis, economics-analysis)
Short squeeze score, IV rank, put/call ratio skew, macro regime (yield curve, recession probability). Risk-adjusted position sizing.

## Conflict Resolution Rules

When phases disagree, apply these priority overrides:
- Technical **SELL** + Fundamental **BUY** → **HOLD** (wait for technical confirmation)
- Insider **BUY** + Short Interest extreme (>20%) → **CAUTION** (investigate divergence)
- DCF **undervalued 30%+** + Technical **BULLISH** → **STRONG BUY** (conviction upgrade)
- Macro **recession >60%** → override all bullish signals → **REDUCE/AVOID**
- 3+ phases unanimous → allow confidence upgrade (MEDIUM → HIGH)

---

## Signal Output

In the output, the box below is followed immediately by this machine-readable footer — the same values as the box, filled in (no placeholders, no comments), so tools can read the result without parsing the box:

```json
{"investskill": "1", "skill": "research-bundle", "ticker": "<TICKER, or null for a portfolio / market-wide view>", "as_of": "<YYYY-MM-DD from Data & Sources>", "signal": "<BULLISH | NEUTRAL | BEARISH>", "confidence": "<HIGH | MEDIUM | LOW>", "horizon": "<SHORT-TERM | MEDIUM-TERM | LONG-TERM>", "score": 0.0, "action": "<BUY | HOLD | SELL>", "conviction": "<STRONG | MODERATE | WEAK>", "retrieval": "<pasted by user | web/tool retrieval | model memory>", "sources": ["<each primary source, dated>"]}
```

```
╔══════════════════════════════════════════════╗
║              INVESTMENT SIGNAL               ║
╠══════════════════════════════════════════════╣
║ Signal:      BULLISH / NEUTRAL / BEARISH     ║
║ Confidence:  HIGH / MEDIUM / LOW             ║
║ Horizon:     SHORT / MEDIUM / LONG-TERM      ║
║ Score:       X.X / 10                        ║
╠══════════════════════════════════════════════╣
║ Action:      BUY / HOLD / SELL               ║
║ Conviction:  STRONG / MODERATE / WEAK        ║
╚══════════════════════════════════════════════╝
```

Score Guide: 8.0–10.0 Strongly Bullish | 6.0–7.9 Moderately Bullish | 4.0–5.9 Neutral | 2.0–3.9 Moderately Bearish | 0.0–1.9 Strongly Bearish
Confidence: HIGH (strong data, clear signals) | MEDIUM (mixed signals) | LOW (limited data, conflicting signals)
Horizon: SHORT-TERM (1 week–3 months) | MEDIUM-TERM (3 months–1 year) | LONG-TERM (1+ years)

**Disclaimer:** Educational analysis only. Not financial advice.

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `create_note` and `update_note`. Tool names may carry a
prefix. If there is no such connector, skip this section silently and work
exactly as the rest of this skill says.

**When:** after all five phases are scored and the weighted score, the
investment thesis and the closing Investment Signal block have been
delivered, and the user has seen them. This step is not part of that output,
and nothing is added to the signal block.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the research thesis and its scores. If there is
   one, offer to update it (`update_note`) instead of making a second one.
2. **Ask once, before the first write,** in two or three lines: that you can
   save the research thesis and its scores as a note, its title, the space
   (`list_spaces`; suggest one, let the user pick), and who will be able to
   see it. A new note is private to the user unless the tool is told
   otherwise: say so, and offer to share it with the space if teammates
   should read it. If the user already answered the AgentTask question for
   this job earlier in this session, use that answer and don't ask again. If
   they say no, go on without AgentTask and don't ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the research thesis and its scores as delivered, and
   the open questions or next steps; write "None" if there are none.
4. **Say what was saved,** with its link.

Never put secrets, keys or private customer data in a note, task or comment.
This step changes nothing else in this skill: it comes after the skill's own
result and does not replace any file or message the skill asks for. If a
call to AgentTask fails, say so in one line and carry on.
