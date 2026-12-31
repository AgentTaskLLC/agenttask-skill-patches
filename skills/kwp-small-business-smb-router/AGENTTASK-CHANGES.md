# AgentTask changes

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/anthropics/knowledge-work-plugins
- Source: https://github.com/anthropics/knowledge-work-plugins/tree/ac1fedc80c3113d3e2dee55b7c5a17ff887d0c25/small-business/skills/smb-router
- Revision copied: ac1fedc80c31
- Author: Anthropic (anthropics/knowledge-work-plugins)
- Licence: Apache-2.0 (upstream text in LICENSE-UPSTREAM)
- Date of changes: 2026-12-31

## What changed

- SKILL.md: added the one-line AgentTask notice under the front matter.
- shared/: copied the shared rule files the skill reads, from the same repository and revision; links updated.
- shared/connector-neutrality.md: removed the Zapier sentence and the Apollo and Clay row from the connector table.
- SKILL.md: added Step 0. The router checks whether a skill is installed before naming it, and offers the upload path when it is not. The "never do the work yourself" rule was adjusted to match.
- SKILL.md and reference/connector-map.md: Zapier, Apollo and Clay removed from routing and from the connector table; links to files in other skills removed.
- LICENSE-UPSTREAM: the repository's licence file, copied unchanged.

## Files edited

- SKILL.md
- reference/connector-map.md
- shared/artifact-style.md
- shared/connector-neutrality.md
- shared/currency-and-locale.md

## Files copied in from elsewhere in the same repository, or added

- shared/artifact-style.md
- shared/connector-call-shapes.md
- shared/connector-neutrality.md
- shared/currency-and-locale.md
- shared/gmail-inbox-traps.md
- shared/quickbooks-report-traps.md
- shared/reference/artifact-example.html

## What this copy can no longer do

- Route tools through Zapier, or prospecting through Apollo or Clay.
