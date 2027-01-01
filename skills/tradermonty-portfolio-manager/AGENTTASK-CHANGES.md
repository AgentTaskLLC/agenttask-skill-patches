# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/tradermonty/claude-trading-skills
- Source: https://github.com/tradermonty/claude-trading-skills/tree/314ee8b3d4a604d0440cb7c068f694ed18471706/skills/portfolio-manager
- Licence: MIT (full text in LICENSE-UPSTREAM)
- Date of changes: 2026-12-31

## What was changed

- `scripts/check_alpaca_connection.py`, `references/alpaca-mcp-setup.md`, `references/alpaca-data-fetch.md`: deleted. They only connected to the Alpaca brokerage.
- `requirements.txt`: deleted. The remaining scripts use the standard library.
- `SKILL.md` and `README.md`: data collection now asks the user to paste or export holdings; key and connection steps removed.
- `references/resource-index.md`: entry for the deleted setup guide removed.
- `scripts/tests/`: left out.
- `scripts/review_csv.py`, `scripts/reconcile_positions.py` and `scripts/normalize_alpaca_positions.py` are unchanged. They read local files, including a positions file saved from Alpaca, and do not connect to it.
- `SKILL.md`: one line added at the top that says this copy was modified.
- `LICENSE-UPSTREAM` and `AGENTTASK-CHANGES.md`: added.

## What this copy can no longer do

- Read a brokerage account live, or fetch account history.

The edited files were checked by reading them and, for Python, by parsing them. The scripts were not run.

## AgentTask step (added 2026-12-31)

One section, "AgentTask (optional)", was added to `SKILL.md`, after "Workflow". With an AgentTask connector in the session, it offers to save the portfolio analysis report as a note, after a search for an existing note and one question to the user. It tells the user that the results can hold personal, legal or financial details. Without a connector the section is skipped. Nothing else was changed or removed for this.
