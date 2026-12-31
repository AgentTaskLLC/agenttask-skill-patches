# AgentTask changes

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/anthropics/knowledge-work-plugins
- Source: https://github.com/anthropics/knowledge-work-plugins/tree/ac1fedc80c3113d3e2dee55b7c5a17ff887d0c25/sales/skills/update-opportunity
- Revision copied: ac1fedc80c31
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
