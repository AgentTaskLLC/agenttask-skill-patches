# AgentTask changes

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/anthropics/knowledge-work-plugins
- Source: https://github.com/anthropics/knowledge-work-plugins/tree/ac1fedc80c3113d3e2dee55b7c5a17ff887d0c25/small-business/skills/pay-the-bills
- Revision copied: ac1fedc80c31
- Author: Anthropic (anthropics/knowledge-work-plugins)
- Licence: Apache-2.0 (upstream text in LICENSE-UPSTREAM)
- Date of changes: 2026-12-31

## What changed

- SKILL.md: added the one-line AgentTask notice under the front matter.
- steps/: copied the skills this workflow runs (ap-processor, cash-flow-snapshot, month-end-prep) from the same repository and revision, each SKILL.md renamed WORKFLOW.md. Reason: the original folder did not contain them.
- shared/: copied the shared rule files those steps read, from the same repository and revision; links updated to the new places.
- SKILL.md: added a short note that says where the steps are.
- shared/connector-neutrality.md: removed the Zapier sentence and the Apollo and Clay row from the connector table.
- steps/cash-flow-snapshot/WORKFLOW.md: a pointer to a spreadsheet skill that is not here now says to use one only if it is installed.
- All files: the paragraph that sent unlisted tools through Zapier (a middleman service with its own account) now says to use a connector the assistant already has, or an export the owner uploads.
- LICENSE-UPSTREAM: the repository's licence file, copied unchanged.

## Files edited

- SKILL.md
- shared/artifact-style.md
- shared/connector-neutrality.md
- shared/currency-and-locale.md
- shared/voice-profile.md
- steps/ap-processor/WORKFLOW.md
- steps/cash-flow-snapshot/WORKFLOW.md
- steps/month-end-prep/WORKFLOW.md

## Files copied in from elsewhere in the same repository, or added

- shared/artifact-style.md
- shared/connector-neutrality.md
- shared/currency-and-locale.md
- shared/personal-data.md
- shared/quickbooks-report-traps.md
- shared/reference/artifact-example.html
- shared/untrusted-content.md
- shared/voice-profile.md
- steps/ap-processor/WORKFLOW.md
- steps/ap-processor/reference/coding_rules.md
- steps/ap-processor/reference/gotchas.md
- steps/ap-processor/reference/intake_and_extraction.md
- steps/ap-processor/reference/matching_and_exceptions.md
- steps/ap-processor/reference/payment_run.md
- steps/cash-flow-snapshot/WORKFLOW.md
- steps/cash-flow-snapshot/reference/examples/worked-example.md
- steps/cash-flow-snapshot/reference/gotchas.md
- steps/cash-flow-snapshot/reference/v2_sources.md
- steps/month-end-prep/WORKFLOW.md
- steps/month-end-prep/reference/close-packet-format.md
- steps/month-end-prep/reference/examples/pl-narrative.md
- steps/month-end-prep/reference/gotchas.md
- steps/month-end-prep/reference/paypal-settlements.md
- steps/month-end-prep/reference/quickbooks-reconcile.md
- steps/month-end-prep/reference/v2_sources.md
- steps/month-end-prep/reference/xero-reconcile.md
- steps/month-end-prep/reference/zoho-books-reconcile.md

## What this copy can no longer do

- Connect an unlisted tool through Zapier.
