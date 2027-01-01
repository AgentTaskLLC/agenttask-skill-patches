# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/Orchestra-Research/AI-Research-SKILLs
- Source: https://github.com/Orchestra-Research/AI-Research-SKILLs/tree/773a52944ba4747a18bd4ae9ade53fff041adcbc/0-autoresearch-skill
- Licence: MIT (full text in LICENSE-UPSTREAM)
- Date: 2026-12-31

## What changed

- `SKILL.md`: removed "runs fully autonomously, do not ask the user for permission", the mandatory 20-minute loop and scheduled job as first action, and the "never stop" rules. Added a short section where scope, budget, rhythm and approvals are agreed.
- `SKILL.md`: asks before paid compute, installs, pushing, sending messages and writing the paper; no automatic messages through chat apps.
- `references/agent-continuity.md`: rewritten as an optional page: interval, end and budget are agreed first, with a stop rule.
- `references/progress-reporting.md`: reports are saved for the user, not sent; scheduled-job wording removed.
- `references/skill-routing.md` and `SKILL.md`: the author's other skills are marked as not included. The two-loop research method is unchanged.
- `templates/research-state.yaml`: added a `limits` block for what was agreed.

## What this copy can no longer do

- It no longer starts an endless background loop by itself or sends results through chat apps.
- The linked domain skills (training, evaluation, paper writing and others) are not in this folder.

## AgentTask step (added 2026-12-31)

One section, "AgentTask (optional)", was added to `SKILL.md`, after "Concluding: Paper Writing". With an AgentTask connector in the session, it offers to save the research findings as a note, after a search for an existing note and one question to the user. Without a connector the section is skipped. Nothing else was changed or removed for this.
