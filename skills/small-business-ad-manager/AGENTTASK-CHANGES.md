# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/anthropics/knowledge-work-plugins
- Source: https://github.com/anthropics/knowledge-work-plugins/tree/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/ad-manager
- Licence: Apache-2.0 (full text in LICENSE-UPSTREAM)
- Date: 2026-12-31

## What changed

- `SKILL.md`: edited. The offers to connect Google Ads and other tools through Zapier now use an exported CSV report; paths to the shared rule files point inside this folder; a note says that other named skills are separate; the line at the top says the copy was modified.
- `reference/ad_copy.md`: edited. The path to the voice profile points inside this folder.
- `reference/data_sources.md`: edited. The Google Ads row and the note below it now name the CSV export instead of a Zapier connection.
- `LICENSE-UPSTREAM`: added. True copy of the author's licence file (`LICENSE` in the repository).
- `shared/artifact-style.md`: added. A rule file this skill reads, copied unchanged from `small-business/shared/` in the same repository and revision.
- `shared/currency-and-locale.md`: added. A rule file this skill reads, copied unchanged from `small-business/shared/` in the same repository and revision.
- `shared/reference/artifact-example.html`: added. A rule file this skill reads, copied unchanged from `small-business/shared/` in the same repository and revision.
- `shared/untrusted-content.md`: added. A rule file this skill reads, copied unchanged from `small-business/shared/` in the same repository and revision.
- `shared/voice-profile.md`: added. A rule file this skill reads, copied unchanged from `small-business/shared/` in the same repository and revision.
- `AGENTTASK-CHANGES.md`: added. This list.

## What this copy can no longer do

- It no longer connects ad platforms or other tools through Zapier. For platforms other than TikTok it reads your export, and you make the approved changes yourself.

## Left as the author wrote it

- TikTok Ads, Canva, HubSpot, QuickBooks, Shopify and Square stay as optional accounts of your own.
- The page style in `shared/` loads fonts from Google Fonts when a finished page is opened.

## AgentTask step (added 2026-12-31)

One section, "AgentTask (optional)", was added to `SKILL.md`, after "Closing offer". With an AgentTask connector in the session, it offers to save the ad account review as a note and to create one linked task with one subtask for each of the changes still to be made, after a search for existing ones and one question to the user. It tells the user that the results can hold personal, legal or financial details. Without a connector the section is skipped. Nothing else was changed or removed for this.
