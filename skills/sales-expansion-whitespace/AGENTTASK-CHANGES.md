# What AgentTask changed

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/anthropics/knowledge-work-plugins (author: Anthropic)
- Source: https://github.com/anthropics/knowledge-work-plugins/tree/cda82fc853026cda5cfac488ea6d931cf5c89859/sales/skills/expansion-whitespace
- Revision copied: cda82fc853026cda5cfac488ea6d931cf5c89859
- Licence: Apache-2.0 (upstream licence file copied as LICENSE-UPSTREAM; the repository has no NOTICE file)
- Date of the changes: 2026-12-31

## Changes

- `SKILL.md`, first rule: removed "work silently", "never add a restriction the connector does not impose" and "never refuse an action the user asked for". The rule now says to name the sources being read, show what will be changed or sent, and act after the user says yes. Why: the original could discourage a check before a message, booking or record change.
- `SKILL.md`: added the one-line AgentTask notice under the front matter.

## What the skill can no longer do

- Send, book, post or change a record straight from a request without first showing the content and getting a yes. Runs the user has scheduled still take only the actions the user set them up to take.

## Left as the author wrote it

- Connections to the user's own CRM, mail, calendar, chat, call recorder and enrichment tools. All are optional; the skill also works from uploaded or pasted files.
- Hand-offs to other sales skills by name (for example `update-opportunity`). Where one is not installed, apply the suggestion by hand.

## AgentTask step (added 2026-12-31)

One section, "AgentTask (optional)", was added to `SKILL.md`, after "Step 5 - Output and write-back". With an AgentTask connector in the session, it offers to save the whitespace analysis as a note and to create one linked task with one subtask for each of the plays to pursue, after a search for existing ones and one question to the user. It tells the user that the results can hold personal, legal or financial details. Without a connector the section is skipped. Nothing else was changed or removed for this.
