# AgentTask changes

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/mukul975/Anthropic-Cybersecurity-Skills
- Source: https://github.com/mukul975/Anthropic-Cybersecurity-Skills/tree/87435c9b130524649ac81fbc06a886d074600ba5/skills/conducting-phishing-incident-response
- Commit: 87435c9b1305
- Licence: Apache-2.0 (see LICENSE-UPSTREAM)
- Date: 2026-12-31

## What was changed

- `scripts/agent.py`: removed the VirusTotal and urlscan.io functions, the API key option and the `requests` package. Added `--verdicts`, a local JSON file with the user's own scanner results. Parsing, hashing and severity rating are unchanged.
- `references/api-reference.md`: rewritten to match.
- `SKILL.md`: URL and attachment checks use the text of the link, the hash and the user's own scanner results; nothing is uploaded or opened.
- `SKILL.md`: purges, blocks, password resets, session revocation and takedown reports are proposed, and the administrator confirms and runs them.

## What this copy can no longer do

- No automatic reputation lookup of links or attachments.
- It does not change mailboxes or accounts itself.

## AgentTask step (added 2026-12-31)

One section, "AgentTask (optional)", was added to `SKILL.md`, after "Output Format". With an AgentTask connector in the session, it offers to save the incident response report as a note and to create one linked task with one subtask for each of the open containment actions and recommendations, after a search for existing ones and one question to the user. It tells the user that the results can hold personal, legal or financial details. Without a connector the section is skipped. Nothing else was changed or removed for this.
