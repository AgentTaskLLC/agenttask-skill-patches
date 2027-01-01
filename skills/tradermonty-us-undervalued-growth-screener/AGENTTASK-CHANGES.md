# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/tradermonty/claude-trading-skills
- Source: https://github.com/tradermonty/claude-trading-skills/tree/314ee8b3d4a604d0440cb7c068f694ed18471706/skills/us-undervalued-growth-screener
- Licence: MIT (full text in LICENSE-UPSTREAM)
- Date of changes: 2026-12-31

## What was changed

- The Financial Modeling Prep connection and its key were removed. The scripts read CSV or JSON files from a folder the user supplies (`--data-dir` or `MARKET_DATA_DIR`).
- `SKILL.md`: edited, instructions rewritten for local files.
- `assets/broad-screen-audit.example.json`: edited, vendor text replaced.
- `assets/broad-screen-results.example.jsonl`: edited, vendor wording or labels replaced.
- `assets/broad-screen-shortlist.example.json`: edited, vendor text replaced.
- `assets/candidate-input.example.json`: edited, vendor text replaced.
- `assets/claude-code-config.example.json`: edited, vendor text replaced.
- `assets/discovery-audit.example.json`: edited, vendor text replaced.
- `assets/discovery-pool.example.jsonl`: edited, vendor wording or labels replaced.
- `assets/enriched-candidate-pool.example.jsonl`: edited, vendor wording or labels replaced.
- `assets/global-sources.example.json`: edited, vendor text replaced.
- `assets/listing-only-input.example.jsonl`: edited, vendor wording or labels replaced.
- `assets/universe-audit-results.example.jsonl`: edited, vendor wording or labels replaced.
- `assets/universe-input.example.jsonl`: edited, vendor wording or labels replaced.
- `references/autonomous-execution.md`: edited, vendor text replaced.
- `references/claude-code-execution.md`: edited, vendor text replaced.
- `references/data-contract.md`: edited, vendor text replaced.
- `references/full-universe-snapshot.md`: edited, vendor text replaced.
- `references/manual-host-fallback.md`: edited, vendor text replaced.
- `references/migration-history.md`: edited, vendor text replaced.
- `references/migration-v3.6-to-v3.6.1.md`: edited, vendor text replaced.
- `references/review-regression-matrix.md`: edited, vendor text replaced.
- `requirements.txt`: edited, package used only for the web calls removed.
- `scripts/estimate_snapshot.py`: edited, vendor wording or labels replaced.
- `scripts/pipeline_common.py`: edited, vendor wording or labels replaced.
- `scripts/pipeline_discover.py`: edited, key and web-call code or messages removed or replaced with the file reader.
- `scripts/pipeline_enrichment.py`: edited, key and web-call code or messages removed or replaced with the file reader.
- `scripts/pipeline_snapshot.py`: edited, key and web-call code or messages removed or replaced with the file reader.
- `scripts/pipeline_universe.py`: edited, key and web-call code or messages removed or replaced with the file reader.
- `scripts/run_pipeline.py`: edited, key and web-call code or messages removed or replaced with the file reader.
- `scripts/skill_version.py`: edited, vendor wording or labels replaced.
- `references/local-data-files.md`: added. Lists the files and columns the scripts read.
- `scripts/local_data_client.py`: added. Reads the user's files in place of the vendor. Adapted from the author's client code.
- `scripts/local_data_reader.py`: added. Reads the user's files in place of the vendor.
- `scripts/fmp_client.py`: removed. `scripts/local_data_client.py`, derived from it, reads files instead.
- `scripts/tests/`: left out (23 files), because many of them test the original vendor connection.
- The author's scoring and screening rules were not changed.
- `SKILL.md`: one line added at the top that says this copy was modified.
- `LICENSE-UPSTREAM` and `AGENTTASK-CHANGES.md`: added.

## What this copy can no longer do

- Download market data from Financial Modeling Prep by itself.
- Scan a wide market unless the user supplies files that cover it.

The edited files were checked by reading them and, for Python, by parsing them. The scripts were not run.

## AgentTask step (added 2026-12-31)

One section, "AgentTask (optional)", was added to `SKILL.md`, after "Output Format". With an AgentTask connector in the session, it offers to save the screening report as a note, after a search for an existing note and one question to the user. Without a connector the section is skipped. Nothing else was changed or removed for this.
