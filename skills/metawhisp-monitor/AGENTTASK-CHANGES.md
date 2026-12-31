# AgentTask changes

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/metawhisp/best-aeo-skill
- Source: https://github.com/metawhisp/best-aeo-skill/tree/224600852709a546fdfc90f9005b67dd54988c39/skills/monitor
- Commit: 224600852709
- Licence: MIT (see LICENSE-UPSTREAM)
- Date: 2026-12-31

## What was changed

- `scripts/` added from the repository root (12 files, Python standard library only: `ai_bot_access.py`, `audit.py`, `author_check.py`, `citation_check.py`, `entity_extractor.py`, `fetch_page.py`, `freshness_check.py`, `llms_txt_check.py`, `quote_extractor.py`, `robots_check.py`, `schema_validate.py`, `statistic_density.py`). They fetch only the site being checked.
- `scripts/audit.py`: fix hints pointed to a `bestaeo` command that is not part of this skill; they are now plain descriptions, and the "apply all in one command" line and a link to the project website are gone. The usage line names the output formats the script accepts.
- `SKILL.md`: the original calls `scripts/monitor.py`, which does not exist in the repository. The assistant runs the audit, keeps a local history file and compares. The score is read from `geoScore`, the name the script writes.
- `SKILL.md`: removed S3, GCS and Postgres storage and webhook, Slack, Discord and email alerts.
- `SKILL.md`: one line added at the top that says this copy was modified.
- `LICENSE-UPSTREAM` and `AGENTTASK-CHANGES.md`: added.

## What this copy can no longer do

- It does not send alerts or run by itself on a schedule.
