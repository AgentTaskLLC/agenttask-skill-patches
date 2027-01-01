# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/anthropics/claude-for-legal
- Source: https://github.com/anthropics/claude-for-legal/tree/4a6c651889c97cc9140580363c73e0eb17379c2b/employment-legal/skills/leave-tracker
- Licence: Apache-2.0 (full text in LICENSE-UPSTREAM)
- Date: 2026-12-31

## What changed

- `shared/leave-tracker-workflow.md`, `shared/log-leave.md`: copied from the same repository (the plugin's agent and its log-leave skill); the skill had only three short steps without them. Their front matter was dropped because they are now plain instructions.
- `SKILL.md`: points to the bundled files; if the plugin's setup file is missing, the user is asked for the needed facts instead.
- `shared/log-leave.md`: fixed day counts are now marked as common defaults to check; "will alert automatically" corrected, because nothing runs by itself.
- All files: commands of the other plugin replaced.

## What this copy can no longer do

- Nothing was removed. The plugin's setup interview is not included.

## AgentTask step (added 2026-12-31)

One section, "AgentTask (optional)", was added to `SKILL.md`, after "Instructions". With an AgentTask connector in the session, it offers to create one task for the weekly leave report with one subtask for each of the leave alerts, after a search for an existing task and one question to the user. It tells the user that the results can hold personal, legal or financial details. Without a connector the section is skipped. Nothing else was changed or removed for this.
