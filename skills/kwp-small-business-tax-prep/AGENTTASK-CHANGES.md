# AgentTask changes

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/anthropics/knowledge-work-plugins
- Source: https://github.com/anthropics/knowledge-work-plugins/tree/ac1fedc80c3113d3e2dee55b7c5a17ff887d0c25/small-business/skills/tax-prep
- Revision copied: ac1fedc80c31
- Author: Anthropic (anthropics/knowledge-work-plugins)
- Licence: Apache-2.0 (upstream text in LICENSE-UPSTREAM)
- Date of changes: 2026-12-31

## What changed

- SKILL.md: added the one-line AgentTask notice under the front matter.
- steps/: copied the skills this workflow runs (month-end-prep, tax-season-organizer) from the same repository and revision, each SKILL.md renamed WORKFLOW.md. Reason: the original folder did not contain them.
- shared/: copied the shared rule files those steps read, from the same repository and revision; links updated to the new places.
- SKILL.md: added a short note that says where the steps are.
- shared/connector-neutrality.md: removed the Zapier sentence and the Apollo and Clay row from the connector table.
- All files: the paragraph that sent unlisted tools through Zapier (a middleman service with its own account) now says to use a connector the assistant already has, or an export the owner uploads.
- LICENSE-UPSTREAM: the repository's licence file, copied unchanged.

## Files edited

- SKILL.md
- shared/artifact-style.md
- shared/connector-neutrality.md
- shared/currency-and-locale.md
- steps/month-end-prep/WORKFLOW.md
- steps/tax-season-organizer/WORKFLOW.md

## Files copied in from elsewhere in the same repository, or added

- shared/artifact-style.md
- shared/connector-neutrality.md
- shared/currency-and-locale.md
- shared/personal-data.md
- shared/quickbooks-report-traps.md
- shared/reference/artifact-example.html
- steps/month-end-prep/WORKFLOW.md
- steps/month-end-prep/reference/close-packet-format.md
- steps/month-end-prep/reference/examples/pl-narrative.md
- steps/month-end-prep/reference/gotchas.md
- steps/month-end-prep/reference/paypal-settlements.md
- steps/month-end-prep/reference/quickbooks-reconcile.md
- steps/month-end-prep/reference/v2_sources.md
- steps/month-end-prep/reference/xero-reconcile.md
- steps/month-end-prep/reference/zoho-books-reconcile.md
- steps/tax-season-organizer/WORKFLOW.md
- steps/tax-season-organizer/reference/calculation-assumptions.md
- steps/tax-season-organizer/reference/connector-queries.md
- steps/tax-season-organizer/reference/examples/quarterly-estimate.md
- steps/tax-season-organizer/reference/examples/year-end-1099.md
- steps/tax-season-organizer/reference/gotchas.md
- steps/tax-season-organizer/reference/output-formats.md

## What this copy can no longer do

- Connect an unlisted tool through Zapier.
