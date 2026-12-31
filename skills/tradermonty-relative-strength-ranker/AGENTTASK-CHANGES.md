# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/tradermonty/claude-trading-skills
- Source: https://github.com/tradermonty/claude-trading-skills/tree/314ee8b3d4a604d0440cb7c068f694ed18471706/skills/relative-strength-ranker
- Licence: MIT (full text in LICENSE-UPSTREAM)
- Date of changes: 2026-12-31

## What was changed

- `scripts/fetch_fmp.py`: deleted. Its only job was downloading from Financial Modeling Prep.
- `SKILL.md`, `references/data-quality.md`, `references/data-sources.md`, `references/input-schema.md` and `references/methodology.md`: the vendor sections were replaced with steps for the user's own files and public membership lists.
- `scripts/tests/`: left out, because part of the tests cover the deleted script.
- `scripts/rank_rs.py` and `scripts/make_demo.py` are unchanged.
- `SKILL.md`: one line added at the top that says this copy was modified.
- `LICENSE-UPSTREAM` and `AGENTTASK-CHANGES.md`: added.

## What this copy can no longer do

- Download prices or index members by itself.

The edited files were checked by reading them and, for Python, by parsing them. The scripts were not run.
