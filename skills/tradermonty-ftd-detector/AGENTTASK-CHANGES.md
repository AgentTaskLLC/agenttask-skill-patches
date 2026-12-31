# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/tradermonty/claude-trading-skills
- Source: https://github.com/tradermonty/claude-trading-skills/tree/314ee8b3d4a604d0440cb7c068f694ed18471706/skills/ftd-detector
- Licence: MIT (full text in LICENSE-UPSTREAM)
- Date of changes: 2026-12-31

## What was changed

- `scripts/fmp_client.py`: deleted. Its only job was calling the Financial Modeling Prep API.
- `scripts/ftd_detector.py`: `--api-key` removed; `--input-dir`, which the author already offered, is now required.
- `scripts/snapshot_client.py` and `references/offline_snapshot.md`: vendor wording removed; the file format is unchanged.
- `SKILL.md`: the fetching steps now ask the user for price files.
- `requirements.txt`: `requests` removed.
- `scripts/tests/`: left out, because the tests cover the deleted client.
- No calculation or scoring rule was changed.
- `SKILL.md`: one line added at the top that says this copy was modified.
- `LICENSE-UPSTREAM` and `AGENTTASK-CHANGES.md`: added.

## What this copy can no longer do

- Download index prices by itself.

The edited files were checked by reading them and, for Python, by parsing them. The scripts were not run.
