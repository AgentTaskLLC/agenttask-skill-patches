# AgentTask changes

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/anthropics/knowledge-work-plugins
- Source: https://github.com/anthropics/knowledge-work-plugins/tree/ac1fedc80c3113d3e2dee55b7c5a17ff887d0c25/small-business/skills/call-list
- Revision copied: ac1fedc80c31
- Author: Anthropic (anthropics/knowledge-work-plugins)
- Licence: Apache-2.0 (upstream text in LICENSE-UPSTREAM)
- Date of changes: 2026-12-31

## What changed

- SKILL.md: added the one-line AgentTask notice under the front matter.
- steps/: copied the skills this workflow runs (lead-triage) from the same repository and revision, each SKILL.md renamed WORKFLOW.md. Reason: the original folder did not contain them.
- shared/: copied the shared rule files those steps read, from the same repository and revision; links updated to the new places.
- SKILL.md: added a short note that says where the steps are.
- All files: the paragraph that sent unlisted tools through Zapier (a middleman service with its own account) now says to use a connector the assistant already has, or an export the owner uploads.
- Apollo and Clay (paid lead-data services) removed from the lead steps. Company details now come from the owner, the customer export or public web pages.
- SKILL.md: when HubSpot is not connected the skill now uses the CSV or pasted-list path that lead-triage already has, instead of stopping.
- LICENSE-UPSTREAM: the repository's licence file, copied unchanged.

## Files edited

- SKILL.md
- shared/artifact-style.md
- shared/currency-and-locale.md
- shared/voice-profile.md
- steps/lead-triage/WORKFLOW.md
- steps/lead-triage/reference/hubspot-scoring.md

## Files copied in from elsewhere in the same repository, or added

- shared/artifact-style.md
- shared/currency-and-locale.md
- shared/reference/artifact-example.html
- shared/voice-profile.md
- steps/lead-triage/WORKFLOW.md
- steps/lead-triage/reference/examples/happy-path-triage.md
- steps/lead-triage/reference/gotchas.md
- steps/lead-triage/reference/hubspot-scoring.md

## What this copy can no longer do

- Connect an unlisted tool through Zapier.
- Look up companies or contacts through Apollo or Clay.
