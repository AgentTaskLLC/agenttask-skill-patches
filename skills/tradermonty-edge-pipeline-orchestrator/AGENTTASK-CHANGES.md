# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/tradermonty/claude-trading-skills
- Source: https://github.com/tradermonty/claude-trading-skills/tree/314ee8b3d4a604d0440cb7c068f694ed18471706/skills/edge-pipeline-orchestrator
- Licence: MIT (full text in LICENSE-UPSTREAM)
- Date of changes: 2026-12-31

## What was changed

- `skills/`: added `edge-candidate-agent`, `edge-hint-extractor`, `edge-concept-synthesizer`, `edge-strategy-designer`, `edge-strategy-reviewer` from the same repository and revision. Their `SKILL.md` files were renamed to `GUIDE.md` so they are not picked up as separate skills. Their scripts are unchanged; tests and agent metadata were left out.
- `scripts/orchestrate_edge_pipeline.py`: the path lookup now points at the bundled folder.
- `requirements.txt`: replaced with the list from `edge-candidate-agent`, which covers every stage.
- `SKILL.md`: prerequisites updated.
- `scripts/tests/`: left out.
- `SKILL.md`: one line added at the top that says this copy was modified.
- `LICENSE-UPSTREAM` and `AGENTTASK-CHANGES.md`: added.

## What this copy can no longer do

- Nothing in the method was removed. The author's optional `--llm-ideas-cmd` option in two stage scripts runs a command the user names; the pipeline does not use it.

The edited files were checked by reading them and, for Python, by parsing them. The scripts were not run.
