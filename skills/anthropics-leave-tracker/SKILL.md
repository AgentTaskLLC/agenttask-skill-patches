---
name: leave-tracker
description: >
  Check open leaves for deadline alerts and required decisions. Surfaces only
  the leaves that require an action and explains why — not a status board.
  Use weekly, or whenever the attorney needs to know which leaves have
  upcoming designation, certification, or exhaustion deadlines.
argument-hint: "[no arguments — works from HRIS or leave-register.yaml]"
---

> Modified by AgentTask on 2026-12-31: nothing removed; the workflow it depends on is now included and works from your own spreadsheet. See AGENTTASK-CHANGES.md.

# /leave-tracker

Checks all open leaves with hard legal deadlines and surfaces only the ones
requiring a decision or action. Not a status board — tells you what you need
to do and why.

## Instructions

1. Read `${CLAUDE_SKILL_DIR}/shared/leave-tracker-workflow.md` and run the full
   workflow (`${CLAUDE_SKILL_DIR}` is the folder this file is in).

   **The practice profile** that the workflow mentions is
   `~/.claude/plugins/config/claude-for-legal/employment-legal/CLAUDE.md`
   if it exists. If it does not, ask the user once for: the states or countries
   where employees work, employer size, where leave data is kept, who to
   escalate to, and whether they are a lawyer. Offer to save the answers next to
   the register. Do not guess them.

   **Research every deadline.** Look up the current rule on an official source
   and cite it. Mark anything you could not check "not confirmed". This is not
   legal advice; an attorney decides.

2. An HRIS connection is optional. If no HRIS is connected and no `~/.claude/plugins/config/claude-for-legal/employment-legal/leave-register.yaml` exists, prompt
   the attorney to upload a leave spreadsheet or use
   `${CLAUDE_SKILL_DIR}/shared/log-leave.md` to add entries.

3. Alerts only for leaves requiring action. Clean leaves summarized one line each.

## Examples

```
/leave-tracker
```

Run this weekly — set a Monday-morning reminder to invoke
`/leave-tracker`. Automated scheduling requires a separate
integration (calendar reminder, cron job, etc.); Claude Code agents do not
self-schedule.
