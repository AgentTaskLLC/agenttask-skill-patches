# AgentTask changes

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/anthropics/knowledge-work-plugins
- Source: https://github.com/anthropics/knowledge-work-plugins/tree/ac1fedc80c3113d3e2dee55b7c5a17ff887d0c25/small-business/skills/build-connector
- Revision copied: ac1fedc80c31
- Author: Anthropic (anthropics/knowledge-work-plugins)
- Licence: Apache-2.0 (upstream text in LICENSE-UPSTREAM)
- Date of changes: 2026-12-31

## What changed

- SKILL.md: added the one-line AgentTask notice under the front matter.
- shared/: copied the shared rule files the skill reads, from the same repository and revision; links updated.
- shared/connector-neutrality.md: removed the Zapier sentence and the Apollo and Clay row from the connector table.
- reference/use-zapier.md: deleted; its only job was the Zapier service.
- SKILL.md, reference/paths.md, reference/discovery.md, reference/gotchas.md: Zapier steps, prices and examples removed; sections renumbered. The order is now existing connector, scheduled export, honest no.
- SKILL.md, Step 5: removed the instruction to note a row in the smb-router skill, which is not in this folder.
- reference/discovery.md, "Reporting the finding": the sample message now describes a scheduled report.
- LICENSE-UPSTREAM: the repository's licence file, copied unchanged.

## Files edited

- SKILL.md
- reference/discovery.md
- reference/gotchas.md
- reference/paths.md
- shared/connector-neutrality.md
- shared/currency-and-locale.md

## Files copied in from elsewhere in the same repository, or added

- shared/connector-neutrality.md
- shared/currency-and-locale.md
- shared/quickbooks-report-traps.md
- shared/untrusted-content.md

## What this copy can no longer do

- Connect a tool that has neither an existing connector nor an export.
- Run on-demand actions or automations through Zapier.
