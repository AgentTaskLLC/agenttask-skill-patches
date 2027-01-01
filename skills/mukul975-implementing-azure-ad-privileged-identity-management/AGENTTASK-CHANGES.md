# AgentTask changes

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/mukul975/Anthropic-Cybersecurity-Skills
- Source: https://github.com/mukul975/Anthropic-Cybersecurity-Skills/tree/87435c9b130524649ac81fbc06a886d074600ba5/skills/implementing-azure-ad-privileged-identity-management
- Commit: 87435c9b1305
- Licence: Apache-2.0 (see LICENSE-UPSTREAM)
- Date: 2026-12-31

## What was changed

- `SKILL.md`: added a start section: audit read-only first, every role change confirmed by the administrator, break-glass accounts left alone, an export accepted instead of a sign-in.
- `SKILL.md`, steps 3 and 4: role-changing calls are for the administrator to review; removing access on a missing answer is their decision.
- `scripts/agent.py` and `references/api-reference.md`: the client secret is read from an environment variable instead of a command-line option.

## What this copy can no longer do

- `--client-secret` no longer exists in `scripts/agent.py`.

## AgentTask step (added 2026-12-31)

One section, "AgentTask (optional)", was added to `SKILL.md`, after "Validation Checklist". With an AgentTask connector in the session, it offers to create one task for the role assignment plan with one subtask for each of the planned role changes, after a search for an existing task and one question to the user. It tells the user that the results can hold personal, legal or financial details. Without a connector the section is skipped. Nothing else was changed or removed for this.
