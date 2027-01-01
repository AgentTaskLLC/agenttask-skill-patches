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

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `list_task_groups`, `create_task` and `create_subtask`. Tool
names may carry a prefix. If there is no such connector, skip this section
silently and work exactly as the rest of this skill says.

**When:** after the leave tracker report has been delivered with its alerts
(immediate, this week, coming up), the user has seen it and the leave
register has been updated. If no leave needs action, skip this step. Say in
the question who will be able to see the task.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a task that already covers the weekly leave report. If there is one, show
   it and offer to reuse it.
2. **Ask once, before the first write,** in two or three lines: that you can
   create one task for the weekly leave report with one subtask for each of
   the leave alerts, how many there are, and the space and group
   (`list_spaces`, `list_task_groups`; suggest one, let the user pick). If
   the user already answered the AgentTask question for this job earlier in
   this session, use that answer and don't ask again. If they say no, go on
   without AgentTask and don't ask again.
3. **After their yes, create it** (`create_task`, then `create_subtask` for
   each of the leave alerts, in the order and with the titles used in the
   weekly leave report). Put one sentence on the goal in the task
   description, and where the full text is. When reusing a task, add only
   the subtasks it lacks and keep what is already written there.
4. **Leave everything open.** Don't assign, start or close anything: the
   user and their team decide who does what.
5. **Say what was created or reused,** with its code or link.

Never put secrets, keys or private customer data in a note, task or comment.
This skill's results can hold personal, legal or financial details. Leave
names and identifying details out of task and subtask titles, and say so in
your question. This step changes nothing else in this skill: it comes after
the skill's own result and does not replace any file or message the skill
asks for. If a call to AgentTask fails, say so in one line and carry on.

## Examples

```
/leave-tracker
```

Run this weekly — set a Monday-morning reminder to invoke
`/leave-tracker`. Automated scheduling requires a separate
integration (calendar reminder, cron job, etc.); Claude Code agents do not
self-schedule.
