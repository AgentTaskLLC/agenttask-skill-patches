# AgentTask changes

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/anthropics/knowledge-work-plugins
- Source: https://github.com/anthropics/knowledge-work-plugins/tree/cda82fc853026cda5cfac488ea6d931cf5c89859/sales/skills/competitive-intelligence
- Revision copied: cda82fc85302
- Author: Anthropic (anthropics/knowledge-work-plugins)
- Licence: Apache-2.0 (upstream text in LICENSE-UPSTREAM)
- Date of changes: 2026-12-31

## What changed

- SKILL.md: added the one-line AgentTask notice under the front matter.
- SKILL.md, first rule: removed "never add a restriction the connector does not impose, and never refuse an action the user asked for". The assistant now shows what will be sent or changed and waits for a yes, unless the request already named the exact content and target. Reason: a person should see an action on a live system before it runs.
- LICENSE-UPSTREAM: the repository's licence file, copied unchanged.

## Files edited

- SKILL.md

## What this copy can no longer do

- Nothing the original did is lost. Sends, posts, bookings and record changes now take one confirmation when the exact action was not already spelled out.

## AgentTask step (added 2026-12-31)

One section, "AgentTask (optional)", was added to `SKILL.md`, after "Mode B - Battlecards and the weekly digest". With an AgentTask connector in the session, it offers to save the competitive analysis as a note, after a search for an existing note and one question to the user. It tells the user that the results can hold personal, legal or financial details. Without a connector the section is skipped. Nothing else was changed or removed for this.
