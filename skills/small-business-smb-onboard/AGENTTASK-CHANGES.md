# AgentTask changes

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/anthropics/knowledge-work-plugins
- Source: https://github.com/anthropics/knowledge-work-plugins/tree/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/smb-onboard
- Revision copied: cda82fc85302
- Author: Anthropic (anthropics/knowledge-work-plugins)
- Licence: Apache-2.0 (upstream text in LICENSE-UPSTREAM)
- Date of changes: 2026-12-31

## What changed

- SKILL.md: added the one-line AgentTask notice under the front matter.
- steps/: copied the skills this workflow runs (brand-style, cash-flow-snapshot, lead-triage, inventory-planner, business-pulse) from the same repository and revision, each SKILL.md renamed WORKFLOW.md. Reason: the original folder did not contain them.
- shared/: copied the shared rule files those steps read, from the same repository and revision; links updated to the new places.
- SKILL.md: added a short note that says where the steps are.
- shared/connector-neutrality.md: removed the Zapier sentence and the Apollo and Clay row from the connector table.
- steps/cash-flow-snapshot/WORKFLOW.md: a pointer to a spreadsheet skill that is not here now says to use one only if it is installed.
- SKILL.md and the WORKFLOW.md files of the steps: the paragraph that sent unlisted tools through Zapier (a middleman service with its own account) now says to use a connector the assistant already has, or an export the owner uploads.
- Apollo and Clay (paid lead-data services) removed from the lead steps. Company details now come from the owner, the customer export or public web pages.
- reference/onboard-checklist.md, reference/gotchas.md, reference/examples/happy-path.md: Zapier options and the Zapier worked example (Branch C) removed; the CSV path stays.
- Edited reference, shared and step files start with a one-line AgentTask notice, and paths in them point inside this folder.
- LICENSE-UPSTREAM: the repository's licence file, copied unchanged.

## Files edited

- SKILL.md
- reference/examples/happy-path.md
- reference/gotchas.md
- reference/onboard-checklist.md
- shared/artifact-style.md
- shared/connector-neutrality.md
- shared/currency-and-locale.md
- shared/voice-profile.md
- steps/brand-style/WORKFLOW.md
- steps/business-pulse/WORKFLOW.md
- steps/cash-flow-snapshot/WORKFLOW.md
- steps/inventory-planner/WORKFLOW.md
- steps/lead-triage/WORKFLOW.md
- steps/lead-triage/reference/hubspot-scoring.md

## Files copied in from elsewhere in the same repository, or added

- shared/artifact-style.md
- shared/connector-call-shapes.md
- shared/connector-neutrality.md
- shared/currency-and-locale.md
- shared/gmail-inbox-traps.md
- shared/quickbooks-report-traps.md
- shared/reference/artifact-example.html
- shared/untrusted-content.md
- shared/voice-profile.md
- steps/brand-style/WORKFLOW.md
- steps/business-pulse/WORKFLOW.md
- steps/business-pulse/reference/data_sources.md
- steps/business-pulse/reference/gotchas.md
- steps/business-pulse/reference/output_template.md
- steps/business-pulse/reference/thresholds.md
- steps/business-pulse/reference/v2_sources.md
- steps/cash-flow-snapshot/WORKFLOW.md
- steps/cash-flow-snapshot/reference/examples/worked-example.md
- steps/cash-flow-snapshot/reference/gotchas.md
- steps/cash-flow-snapshot/reference/v2_sources.md
- steps/inventory-planner/WORKFLOW.md
- steps/inventory-planner/reference/data_sources.md
- steps/inventory-planner/reference/gotchas.md
- steps/inventory-planner/reference/po_drafting.md
- steps/inventory-planner/reference/seasonality.md
- steps/inventory-planner/reference/velocity_and_reorder.md
- steps/lead-triage/WORKFLOW.md
- steps/lead-triage/reference/examples/happy-path-triage.md
- steps/lead-triage/reference/gotchas.md
- steps/lead-triage/reference/hubspot-scoring.md

## What this copy can no longer do

- Connect an unlisted tool through Zapier.
- Look up companies or contacts through Apollo or Clay.
