# Input reports

Added by AgentTask. The original skill reads JSON reports written by the
author's other skills. If the user does not have them, write the files from
figures the user supplies or from public sources named in the report. The
field list below comes from `scripts/report_loader.py`.

Save each file in the reports folder as `<prefix>YYYY-MM-DD_HHMMSS.json`.

## Required (5)

`market_breadth_` and `uptrend_analysis_`: score 0-100, higher is healthier.

```json
{"composite": {"composite_score": 55, "zone": "Neutral", "exposure_guidance": "", "active_warnings": []}}
```

`market_top_`: score 0-100, higher means more risk of a top.

```json
{"composite": {"composite_score": 35, "zone": "Early Warning", "risk_budget": "", "strongest_warning": {}}}
```

`macro_regime_`: `current_regime` is one of the regimes in `conviction_matrix.md`.

```json
{"composite": {"composite_score": 40, "zone": "Transition"},
 "regime": {"current_regime": "transitional", "regime_label": "Transitional", "confidence": "low",
            "transition_probability": {"level": "moderate", "probability_range": ""}}}
```

`ftd_detector_`: `combined_state` is a state such as `NO_SIGNAL`, `RALLY_ATTEMPT` or `FTD_CONFIRMED`.

```json
{"market_state": {"combined_state": "NO_SIGNAL", "dual_confirmation": false, "ftd_index": null},
 "quality_score": {"total_score": 0, "signal": "No FTD"},
 "post_ftd_distribution": {"distribution_count": 0}, "ftd_invalidation": {"days_since_ftd": null}}
```

## Optional (3)

- `vcp_screener_`: `results[].rating`, `metadata.funnel.universe`, `metadata.funnel.trend_template_passed`
- `theme_detector_`: `themes.all[]` with `heat`, `stage`, `direction`; `summary.bullish_count`
- `canslim_screener_`: `results[].composite_score`; `metadata.market_condition.M_score` and `trend`

## Rules

- The numbers above show the shape only. Never submit them as real readings.
- A score the assistant judged itself is an estimate. Say so in the report, with
  the evidence used for it.
- If one of the five readings cannot be supported, stop and say which one is
  missing. A field left out is read as 0 or unknown, which changes the result.
