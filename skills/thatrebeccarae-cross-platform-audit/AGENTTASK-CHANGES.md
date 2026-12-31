# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/thatrebeccarae/claude-marketing
- Source: https://github.com/thatrebeccarae/claude-marketing/tree/3de384f0e2311bb2710a7fe0d8051f0507ab5fd2/skills/cross-platform-audit
- Licence: MIT (full text in LICENSE-UPSTREAM)
- Date of changes: 2026-12-31

## What was changed

- `shared/scoring-system.md`: added from the same repository.
- `platforms/google-ads`, `platforms/facebook-ads`, `platforms/microsoft-ads`: added `CHECKS.md`, `REFERENCE.md` and `EXAMPLES.md`; each `SKILL.md` was added as `GUIDE.md` so it is not picked up as a separate skill.
- All files: paths now point inside this folder, and the `git clone` install blocks were removed.
- `SKILL.md`: the deck step no longer calls `pro-deck-builder`; links to other optional skills removed; the audit works from exports, screenshots or pasted metrics.
- `SKILL.md`: one line added at the top that says this copy was modified.
- `LICENSE-UPSTREAM` and `AGENTTASK-CHANGES.md`: added.

## What this copy can no longer do

- Hand the report to the author's separate deck-building skill.

The edited files were checked by reading them and, for Python, by parsing them. The scripts were not run.
