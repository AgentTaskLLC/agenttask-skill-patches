# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/nowork-studio/toprank
- Source: https://github.com/nowork-studio/toprank/tree/7ab4b9fa8acd551f0ce326e1f21a62ee24fdeafd/skills/search-console
- Author: NotFair / Toprank Contributors
- Licence: MIT (see LICENSE-UPSTREAM)
- Date: 2026-12-31

## What changed

- `SKILL.md`: Replaced a one-line pointer with the text of `analytics/search-console/WORKFLOW.md` from the same repository. Why: the folder did not work alone.
- `SKILL.md`: Removed the NotFair connector, sign-in and reconnect steps, from the description too. Why: they need a NotFair account.
- `SKILL.md`: Added how to export the data from Search Console, and the 1,000-row limit of its exports.
- `SKILL.md`: Brought in the rules that still apply from `analytics/shared/operating-contract.md` and a shortened form of `docs/safety.md`. Why: both were outside the folder.
- `SKILL.md`: Sitemap changes are made by the user, or through their own connector after a clear yes.
- `SKILL.md`: Removed hand-offs to other skills that are not included.
- `SKILL.md`: Added the one-line notice at the top. Added `LICENSE-UPSTREAM` and this file.

## What it can no longer do

It cannot connect to Search Console through NotFair or fetch live data by itself. Without a connector of their own, the user uploads exports and submits sitemaps by hand.
