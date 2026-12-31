# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/anthropics/knowledge-work-plugins
- Source: https://github.com/anthropics/knowledge-work-plugins/tree/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/social-content-engine
- Licence: Apache-2.0 (full text in LICENSE-UPSTREAM)
- Date: 2026-12-31

## What changed

- `SKILL.md`: edited. The publishing step now uses only the scheduling CSV the original kept as a fallback; the offer to connect tools through Zapier now asks for an export; paths to shared files point inside this folder; a note says that other named skills are separate; the line at the top says the copy was modified.
- `reference/calendar.md`: edited. The note that HubSpot's queue is the record now says to ask the owner what has gone out.
- `reference/canva-api.md`: edited. Two mentions of HubSpot attachments now name the scheduling CSV.
- `reference/examples/okonkwo-campaign.md`: edited. The worked example uses the CSV without mentioning HubSpot; one path points inside this folder.
- `reference/gotchas.md`: edited. Two entries that named HubSpot now describe the calendar and the scheduling CSV; one path points inside this folder.
- `reference/publishing.md`: edited. The HubSpot calls and plan check were removed; the CSV section is now the only path, with short rules on dates, images and import.
- `LICENSE-UPSTREAM`: added. True copy of the author's licence file (`LICENSE` in the repository).
- `shared/artifact-style.md`: added. A rule file this skill reads, copied unchanged from `small-business/shared/` in the same repository and revision.
- `shared/currency-and-locale.md`: added. A rule file this skill reads, copied unchanged from `small-business/shared/` in the same repository and revision.
- `shared/reference/artifact-example.html`: added. A rule file this skill reads, copied unchanged from `small-business/shared/` in the same repository and revision.
- `shared/untrusted-content.md`: added. A rule file this skill reads, copied unchanged from `small-business/shared/` in the same repository and revision.
- `shared/voice-profile.md`: added. A rule file this skill reads, copied unchanged from `small-business/shared/` in the same repository and revision.
- `AGENTTASK-CHANGES.md`: added. This list.

## What this copy can no longer do

- It no longer schedules posts in HubSpot. You import the CSV into your own scheduler.
- It cannot see what has already gone out; you tell it.
- It no longer offers to connect an unlisted tool through Zapier.

## Left as the author wrote it

- Canva, Shopify, Mailchimp, Notion and Trello stay as optional accounts of your own.
- The page style in `shared/` loads fonts from Google Fonts when a finished page is opened.
