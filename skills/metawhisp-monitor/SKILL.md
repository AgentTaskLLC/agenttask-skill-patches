---
name: monitor
parent: best-aeo-skill
description: Track GEO Score over time. Detects regressions, keeps a local history file. Detects content decay (3.2× citation drop after 30 days). Use when the user asks to "monitor", "track over time", "alert on drop", or "set up GEO regression gate".
---

> Modified by AgentTask on 2026-12-31: remote storage and webhook, Slack and email alerts removed, missing audit scripts added. See AGENTTASK-CHANGES.md.

# monitor — sub-skill

Longitudinal tracking of GEO Score with regression detection.

## When to invoke
- "Set up monitoring for https://yoursite.com"
- "Alert me if GEO score drops below 80"
- "Add GEO regression gate to CI"
- "Track content decay across my blog"

## Features
- Stores history in `.bestaeo/history.json` in the project
- Reports a score drop in the chat
- Content decay detection (flags articles >30 days old with declining score)
- Optional CI gate: a short step the user adds to their own pipeline

## Inputs
- One or more page URLs
- Threshold (default: 80)
- Allowed drop since the last run (default: 5 points)

## Run
```bash
python3 "<this skill's folder>/scripts/audit.py" --url https://example.com --format json
```

1. Read `geoScore` and the vector scores from the JSON.
2. Append `{date, url, geo_score, vectors}` (`geo_score` holds the `geoScore` value) to `.bestaeo/history.json`. Create it on the first run and tell the user where it is.
3. Compare with the last entry for that URL. Report a drop larger than allowed, a score below the threshold, and which vector moved.
4. Flag pages older than 30 days whose score is falling.

Each check runs when the user asks. For regular checks, tell the user they can set up a scheduled task in their own tool; do not create one without asking. For a CI gate, write a step that runs the command and fails when `geoScore` is below the threshold, and show it before adding it.
