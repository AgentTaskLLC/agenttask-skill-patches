# AgentTask changes

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/anthropics/knowledge-work-plugins
- Source: https://github.com/anthropics/knowledge-work-plugins/tree/ac1fedc80c3113d3e2dee55b7c5a17ff887d0c25/small-business/skills/report-pack
- Revision copied: ac1fedc80c31
- Author: Anthropic (anthropics/knowledge-work-plugins)
- Licence: Apache-2.0 (upstream text in LICENSE-UPSTREAM)
- Date of changes: 2026-12-31

## What changed

- SKILL.md: added the one-line AgentTask notice under the front matter.
- steps/: copied the skills this workflow runs (report-builder, business-pulse) from the same repository and revision, each SKILL.md renamed WORKFLOW.md. Reason: the original folder did not contain them.
- shared/: copied the shared rule files those steps read, from the same repository and revision; links updated to the new places.
- SKILL.md: added a short note that says where the steps are.
- shared/connector-neutrality.md: removed the Zapier sentence and the Apollo and Clay row from the connector table.
- All files: the paragraph that sent unlisted tools through Zapier (a middleman service with its own account) now says to use a connector the assistant already has, or an export the owner uploads.
- SKILL.md, Step 4: the skill told the owner a weekly run was set even when nothing was scheduled. It now follows the plugin's own rule in shared/chain-seams.md: schedule for real, or say it cannot.
- LICENSE-UPSTREAM: the repository's licence file, copied unchanged.

## Files edited

- SKILL.md
- shared/artifact-style.md
- shared/connector-neutrality.md
- shared/currency-and-locale.md
- steps/business-pulse/WORKFLOW.md
- steps/report-builder/WORKFLOW.md

## Files copied in from elsewhere in the same repository, or added

- shared/absent-is-not-zero.md
- shared/artifact-style.md
- shared/chain-seams.md
- shared/connector-call-shapes.md
- shared/connector-neutrality.md
- shared/currency-and-locale.md
- shared/gmail-inbox-traps.md
- shared/quickbooks-report-traps.md
- shared/reference/artifact-example.html
- steps/business-pulse/WORKFLOW.md
- steps/business-pulse/reference/data_sources.md
- steps/business-pulse/reference/gotchas.md
- steps/business-pulse/reference/output_template.md
- steps/business-pulse/reference/thresholds.md
- steps/business-pulse/reference/v2_sources.md
- steps/report-builder/WORKFLOW.md
- steps/report-builder/reference/data_sources.md
- steps/report-builder/reference/gotchas.md
- steps/report-builder/reference/output_template.md
- steps/report-builder/reference/report_spec.md
- steps/report-builder/reference/saved_reports.md

## What this copy can no longer do

- Connect an unlisted tool through Zapier.
