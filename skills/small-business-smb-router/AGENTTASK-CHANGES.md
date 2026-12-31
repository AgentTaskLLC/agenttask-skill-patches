# What AgentTask changed

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/anthropics/knowledge-work-plugins
- Source: https://github.com/anthropics/knowledge-work-plugins/tree/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/smb-router
- Licence: Apache-2.0 (LICENSE-UPSTREAM, copied from the repository root)
- Date of the changes: 2026-12-31

## Changes

- `shared/plugin/shared/`: added. The rule files this skill reads, copied from `small-business/shared/` in the same repository and revision. All are unchanged except `connector-neutrality.md` (see below).
- `shared/plugin/skills/`: added. Copies of the companion skills this one calls (ad-manager, ap-processor, brand-style, build-agent, build-connector, business-pulse, call-list, canva-creator, cash-flow-snapshot, close-month, content-strategy, contract-review, crm-autopilot, grant-rfp-writer, grow-pipeline, growth-pulse, hiring-screener, inbox-manager, inventory-planner, invoice-chase, job-post-builder, lead-finder, lead-triage, marketing-monday, monday-brief, month-end-prep, outreach-composer, pay-the-bills, payroll-prep, plan-payroll, proposal-builder, reactivate, report-builder, report-pack, restock, review-reputation, seo-ai-visibility, smb-onboard, social-content-engine, speed-to-lead, tax-prep, tax-season-organizer, ticket-deflector). Each `SKILL.md` was renamed `GUIDE.md` so assistants do not load it as a separate skill; the text is the author's except for the edits below.
- `SKILL.md`: paths to the shared rule files now point inside this folder.
- `reference/connector-map.md`: paths to the shared rule files and to three companion reference files (one of `cash-flow-snapshot`, two of `month-end-prep`) now point inside this folder.
- `shared/plugin/skills/growth-pulse/reference/data_sources.md`: one path now says `GUIDE.md` instead of `SKILL.md`.
- `SKILL.md`, `reference/connector-map.md`, `shared/plugin/shared/connector-neutrality.md`: the lines that offered to connect an unlisted tool through Zapier now name the connector directory first and an export otherwise.
- The same offer in the closing section of these guides was changed in the same way: `shared/plugin/skills/ad-manager/GUIDE.md`, `shared/plugin/skills/ap-processor/GUIDE.md`, `shared/plugin/skills/business-pulse/GUIDE.md`, `shared/plugin/skills/call-list/GUIDE.md`, `shared/plugin/skills/canva-creator/GUIDE.md`, `shared/plugin/skills/cash-flow-snapshot/GUIDE.md`, `shared/plugin/skills/close-month/GUIDE.md`, `shared/plugin/skills/content-strategy/GUIDE.md`, `shared/plugin/skills/contract-review/GUIDE.md`, `shared/plugin/skills/crm-autopilot/GUIDE.md`, `shared/plugin/skills/grant-rfp-writer/GUIDE.md`, `shared/plugin/skills/grow-pipeline/GUIDE.md`, `shared/plugin/skills/growth-pulse/GUIDE.md`, `shared/plugin/skills/hiring-screener/GUIDE.md`, `shared/plugin/skills/inbox-manager/GUIDE.md`, `shared/plugin/skills/inventory-planner/GUIDE.md`, `shared/plugin/skills/invoice-chase/GUIDE.md`, `shared/plugin/skills/job-post-builder/GUIDE.md`, `shared/plugin/skills/lead-finder/GUIDE.md`, `shared/plugin/skills/lead-triage/GUIDE.md`, `shared/plugin/skills/marketing-monday/GUIDE.md`, `shared/plugin/skills/monday-brief/GUIDE.md`, `shared/plugin/skills/month-end-prep/GUIDE.md`, `shared/plugin/skills/outreach-composer/GUIDE.md`, `shared/plugin/skills/pay-the-bills/GUIDE.md`, `shared/plugin/skills/payroll-prep/GUIDE.md`, `shared/plugin/skills/plan-payroll/GUIDE.md`, `shared/plugin/skills/proposal-builder/GUIDE.md`, `shared/plugin/skills/reactivate/GUIDE.md`, `shared/plugin/skills/report-builder/GUIDE.md`, `shared/plugin/skills/report-pack/GUIDE.md`, `shared/plugin/skills/restock/GUIDE.md`, `shared/plugin/skills/review-reputation/GUIDE.md`, `shared/plugin/skills/seo-ai-visibility/GUIDE.md`, `shared/plugin/skills/social-content-engine/GUIDE.md`, `shared/plugin/skills/speed-to-lead/GUIDE.md`, `shared/plugin/skills/tax-prep/GUIDE.md`, `shared/plugin/skills/tax-season-organizer/GUIDE.md`, `shared/plugin/skills/ticket-deflector/GUIDE.md`.
- `shared/plugin/skills/ad-manager/GUIDE.md`, `shared/plugin/skills/ad-manager/reference/data_sources.md`: Google Ads and other ad platforms now use a CSV export instead of a Zapier connection.
- `shared/plugin/skills/smb-onboard/GUIDE.md`, `shared/plugin/skills/smb-onboard/reference/gotchas.md`, `shared/plugin/skills/smb-onboard/reference/onboard-checklist.md`: the Zapier option was removed; the CSV path stays.
- `shared/plugin/skills/smb-onboard/reference/examples/happy-path.md`: the Zapier option and the Zapier worked example (Branch C) were removed.
- `shared/plugin/skills/build-connector/GUIDE.md`, `shared/plugin/skills/build-connector/reference/discovery.md`, `shared/plugin/skills/build-connector/reference/paths.md`, `shared/plugin/skills/build-connector/reference/gotchas.md`: the Zapier path, its cost notes and its examples were removed; the connector directory, exports and the honest no stay, and the sections were renumbered.
- `shared/plugin/skills/build-connector/reference/use-zapier.md`: removed. It only explained how to set up Zapier.
- `SKILL.md`: a paragraph added at the top that says where the companion guides are and that connected accounts are optional.
- `SKILL.md`: one line added at the top that says this copy was modified.
- `LICENSE-UPSTREAM` and `AGENTTASK-CHANGES.md`: added.

## What this copy can no longer do

- It no longer connects an unlisted tool through Zapier. If the connector directory has nothing, the guides use a scheduled or manual export.

The included guides still depend on the accounts the owner connects, or on exports.
