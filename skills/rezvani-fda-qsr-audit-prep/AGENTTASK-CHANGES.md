# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/alirezarezvani/claude-skills
- Source: https://github.com/alirezarezvani/claude-skills/tree/40b19f35dbeb989f87fae219f700cbc7af635a61/compliance-os/skills/fda-qsr-audit-prep
- Licence: MIT (full text in LICENSE-UPSTREAM, copied from `LICENSE`)
- Date: 2026-12-31

The author does not endorse AgentTask or this copy.

## What changed

Only `SKILL.md` was changed (AgentTask step, wave 1):

- A one-line notice that AgentTask modified the file was added below the front matter.
- One section, "AgentTask (optional)", was added after "Output Format". With an AgentTask connector in the session, it offers to save the FDA QSR audit prep report as a note and to create one linked task with one subtask for each of the Top 3 Actions, after a search for existing ones and one question to the user. Without a connector the section is skipped.

`LICENSE-UPSTREAM` and this file were added. Every other file is an unchanged copy.

## What was removed

Nothing was removed, and no sentence of the author was edited.

## Needs

This copy holds only the skill's own folder. The text points to these, which are not included here:

- `vendor/ra-qm-team/fda-consultant-specialist/` in the same plugin (its `SKILL.md` and the scripts `qsr_compliance_checker.py`, `fda_submission_tracker.py` and `hipaa_risk_assessment.py`)
- `../../skills/compliance-os/scripts/audit_simulator.py` (script of another skill in the same plugin)
- `../../agents/cs-fda-qsr-auditor.md` (agent file of the same plugin)
- `compliance-readiness`, `iso13485-audit-prep`, `gdpr-audit-prep` and `/c-level-agents:gc-review` (other skills or commands of the same repository, for routing)
