# AgentTask changes

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/anthropics/knowledge-work-plugins
- Source: https://github.com/anthropics/knowledge-work-plugins/tree/ac1fedc80c3113d3e2dee55b7c5a17ff887d0c25/small-business/skills/grow-pipeline
- Revision copied: ac1fedc80c31
- Author: Anthropic (anthropics/knowledge-work-plugins)
- Licence: Apache-2.0 (upstream text in LICENSE-UPSTREAM)
- Date of changes: 2026-12-31

## What changed

- SKILL.md: added the one-line AgentTask notice under the front matter.
- steps/: copied the skills this workflow runs (lead-finder, outreach-composer, crm-autopilot) from the same repository and revision, each SKILL.md renamed WORKFLOW.md. Reason: the original folder did not contain them.
- shared/: copied the shared rule files those steps read, from the same repository and revision; links updated to the new places.
- SKILL.md: added a short note that says where the steps are.
- shared/connector-neutrality.md: removed the Zapier sentence and the Apollo and Clay row from the connector table.
- All files: the paragraph that sent unlisted tools through Zapier (a middleman service with its own account) now says to use a connector the assistant already has, or an export the owner uploads.
- Apollo and Clay (paid lead-data services) removed from the lead steps. Company details now come from the owner, the customer export or public web pages.
- LICENSE-UPSTREAM: the repository's licence file, copied unchanged.

## Files edited

- SKILL.md
- shared/artifact-style.md
- shared/connector-neutrality.md
- shared/currency-and-locale.md
- shared/voice-profile.md
- steps/crm-autopilot/WORKFLOW.md
- steps/lead-finder/WORKFLOW.md
- steps/lead-finder/reference/gotchas.md
- steps/lead-finder/reference/output_template.md
- steps/lead-finder/reference/sourcing.md
- steps/outreach-composer/WORKFLOW.md

## Files copied in from elsewhere in the same repository, or added

- shared/artifact-style.md
- shared/connector-call-shapes.md
- shared/connector-neutrality.md
- shared/crm-of-record.md
- shared/currency-and-locale.md
- shared/gmail-inbox-traps.md
- shared/quickbooks-report-traps.md
- shared/reference/artifact-example.html
- shared/tenant-scope.md
- shared/untrusted-content.md
- shared/voice-profile.md
- steps/crm-autopilot/WORKFLOW.md
- steps/crm-autopilot/reference/cleanup-checklist.md
- steps/crm-autopilot/reference/examples/cleanup-deal.md
- steps/crm-autopilot/reference/examples/log-call-happy-path.md
- steps/crm-autopilot/reference/examples/log-email-happy-path.md
- steps/crm-autopilot/reference/gotchas.md
- steps/crm-autopilot/reference/hubspot-fields.md
- steps/crm-autopilot/reference/lightweight_crm.md
- steps/crm-autopilot/reference/salesforce-fields.md
- steps/crm-autopilot/reference/standing_mode.md
- steps/lead-finder/WORKFLOW.md
- steps/lead-finder/reference/gotchas.md
- steps/lead-finder/reference/icp_method.md
- steps/lead-finder/reference/output_template.md
- steps/lead-finder/reference/scoring.md
- steps/lead-finder/reference/sourcing.md
- steps/outreach-composer/WORKFLOW.md
- steps/outreach-composer/reference/gotchas.md
- steps/outreach-composer/reference/output_template.md
- steps/outreach-composer/reference/sequence_patterns.md
- steps/outreach-composer/reference/slop_test.md

## What this copy can no longer do

- Connect an unlisted tool through Zapier.
- Look up companies or contacts through Apollo or Clay.
