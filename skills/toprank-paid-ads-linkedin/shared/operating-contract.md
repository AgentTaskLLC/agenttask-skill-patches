# Paid Ads Operating Contract

Read this before any paid-media analysis, recommendation, or mutation. Account data comes from [`data-access.md`](data-access.md): a supplied export, or the user's own connection to the platform. Keep reads and changes within what that source allows.

## Evidence and money

1. Read the connected account, supplied export, or source artifact before making a recommendation. State the source, currency, date window, attribution model, and denominator beside every material metric.
2. Verify conversion tracking before declaring a CPA, ROAS, or waste finding actionable. If tracking is unverified, frame performance conclusions as provisional.
3. Show the current state, proposed state, daily and implied monthly spend, scope, and expected observation window before a change that can affect delivery or spend.
4. Obtain explicit approval for every spend-increasing action, campaign enablement, budget change, bid change, or irreversible deletion. Create campaigns paused where the connected platform supports creation; never assume that a plan is live.
5. Use capabilities whose current contract supports the requested change. Read the changed entity back and report the confirmed result, including any partial failure.
6. Prefer the narrowest reversible intervention. Change one material variable at a time unless the user approves a bundled, clearly itemized operation.

## Capability boundary

Route work to the platform skill, when it is installed, instead of recreating its procedures:

| Need | Use |
|---|---|
| Google Ads account setup, audit, management, copy, assets, or landing-page diagnosis | `/google-ads-audit`, `/google-ads`, `/google-ads-copy`, `/google-ads-assets`, or `/google-ads-landing` |
| Meta account setup, audit, management, or creative briefs | `/meta-ads-audit`, `/meta-ads`, or `/meta-ads-creative` |
| X Ads account analysis, campaigns, line items, targeting, creative, audiences, or mutations | `/paid-ads-x` |
| LinkedIn Ads account analysis, campaign groups, campaigns, creatives, targeting, conversions, leads, or mutations | `/paid-ads-linkedin` |
| Reddit Ads account analysis, campaigns, ad groups, ads, targeting, audiences, pixels, or mutations | `/paid-ads-reddit` |
| TikTok Ads account analysis, delivery entities, targeting, creative, or mutations | `/paid-ads-tiktok` |

Without the user's own connection, treat every platform as a planning and evidence-review workflow. Never invent tool names, account access, platform limits, or a published campaign. Ask for an export, a read-only connector, or a human operator in the platform UI when needed.

## Reviewable artifacts

Use the following statuses consistently:

- `draft` — needs a decision or missing evidence.
- `ready_for_review` — sufficiently specified for a user or operator to approve.
- `approved_to_publish` — the user approved the exact scope; still check that the user's connection supports it before attempting publication.
- `published` — read back from a verified platform surface.

Do not call a brief, recommendation, or generated asset published.
