# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/anthropics/knowledge-work-plugins
- Source: https://github.com/anthropics/knowledge-work-plugins/tree/ac1fedc80c3113d3e2dee55b7c5a17ff887d0c25/small-business/skills/canva-creator
- Licence: Apache-2.0 (full text in LICENSE-UPSTREAM)
- Date: 2026-12-31

## What changed

- `SKILL.md`: edited. HubSpot scheduling (description, scope, pre-flight, Stage 5, approval gates) became the scheduling CSV the original kept as a fallback; the offer to connect tools through Zapier now asks for an export; paths to shared files point inside this folder; a note says that other named skills are separate; the line at the top says the copy was modified.
- `reference/canva-api.md`: edited. Two mentions of HubSpot attachments now name the scheduling CSV.
- `reference/examples/boutique-brief-campaign.md`: edited. The worked example ends with the scheduling CSV instead of a HubSpot queue.
- `reference/gotchas.md`: edited. Two entries that named HubSpot now describe the scheduling CSV.
- `reference/hubspot-staging.md`: removed. It described the HubSpot calls; its CSV section moved to `reference/scheduling-csv.md`.
- `LICENSE-UPSTREAM`: added. True copy of the author's licence file (`LICENSE` in the repository).
- `reference/scheduling-csv.md`: added. The author's CSV format, with short rules on dates, images and import.
- `reference/shopify-assets.md`: added. Copied unchanged from the `social-content-engine` skill in the same repository, because this skill reads it.
- `shared/artifact-style.md`: added. A rule file this skill reads, copied unchanged from `small-business/shared/` in the same repository and revision.
- `shared/connector-neutrality.md`: added. A rule file this skill reads, from `small-business/shared/` in the same repository; the sentence about reaching unlisted tools through Zapier now names an export or pasted figures.
- `shared/currency-and-locale.md`: added. A rule file this skill reads, copied unchanged from `small-business/shared/` in the same repository and revision.
- `shared/reference/artifact-example.html`: added. A rule file this skill reads, copied unchanged from `small-business/shared/` in the same repository and revision.
- `AGENTTASK-CHANGES.md`: added. This list.

## What this copy can no longer do

- It no longer schedules posts in HubSpot. You import the CSV into your own scheduler.
- It no longer offers to connect an unlisted tool through Zapier.

## Left as the author wrote it

- Canva is the subject of the skill and needs your own account. Shopify or Square stay optional.
- The page style in `shared/` loads fonts from Google Fonts when a finished page is opened.
