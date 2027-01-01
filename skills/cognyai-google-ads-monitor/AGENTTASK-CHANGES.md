# What AgentTask changed

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/cognyai/claude-code-marketing-skills
- Source: https://github.com/cognyai/claude-code-marketing-skills/tree/d8e27b148678cf6ee2728bd04df538383c7b25a3/skills/google-ads-monitor
- Licence: MIT (LICENSE-UPSTREAM, copied from the repository root)
- Date of the changes: 2026-12-31

## Changes

- `SKILL.md`, front matter: the Cogny requirement and its tool list were removed.
- `SKILL.md`: the Cogny sign-up, connection setup and health checks were removed. The skill now asks the user for exports, or uses a read connector they already have.
- `SKILL.md`: each tool call was replaced with the export or report that holds the same fields. The checks, thresholds, scoring, report template and author credit are kept.
- `SKILL.md`: findings go in the report instead of a Cogny account.
- `SKILL.md`: last week's numbers are kept in a file in the user's folder instead of a Cogny account.
- `SKILL.md`: a recurring schedule is set up only if the user asks.
- `SKILL.md`: one line added at the top that says this copy was modified.
- `LICENSE-UPSTREAM` and `AGENTTASK-CHANGES.md`: added.

## What this copy can no longer do

- It does not pull live numbers by itself unless the user already has a read connector for the platform.
- It does not save findings to a Cogny account.

## AgentTask step (added 2026-12-31)

One section, "AgentTask (optional)", was added to `SKILL.md`, after "Listing findings". With an AgentTask connector in the session, it offers to save the weekly ads report as a note and to create one linked task with one subtask for each of the findings to fix, after a search for existing ones and one question to the user. It tells the user that the results can hold personal, legal or financial details. Without a connector the section is skipped. Nothing else was changed or removed for this.
