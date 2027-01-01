# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/nowork-studio/toprank
- Source: https://github.com/nowork-studio/toprank/tree/7ab4b9fa8acd551f0ce326e1f21a62ee24fdeafd/skills/local-seo
- Author: NotFair / Toprank Contributors; the workflow credits claude-seo by Agrici Daniel (MIT) as its inspiration
- Licence: MIT (see LICENSE-UPSTREAM)
- Date: 2026-12-31

## What changed

- `SKILL.md`: Replaced a one-line pointer with the full text of `seo/local-seo/WORKFLOW.md` from the same repository. Why: the folder did not work alone.
- `SKILL.md`: Put a shortened form of the repository's `docs/safety.md` in the Safety section. Why: that file was outside the folder.
- `SKILL.md`: Replaced the link to `seo/shared/preamble.md` with an "Evidence and access" section. Why: the original pointed to a NotFair sign-in.
- `SKILL.md`: Removed the NotFair Google Business Profile connector step; listing fields are read from the public listing or pasted. Why: it needs a NotFair account.
- `SKILL.md`: Removed hand-offs to other skills that are not included, from the description and Phase 5.
- `SKILL.md`: "Crawl the site" now says to read the main pages and name them, so coverage is not overstated.
- `SKILL.md`: Added the one-line notice at the top. Added `LICENSE-UPSTREAM` and this file.

## What it can no longer do

It cannot read or edit a Google Business Profile or Search Console account through NotFair. The user pastes those details.

## AgentTask step (added 2026-12-31)

One section, "AgentTask (optional)", was added to `SKILL.md`, after "Phase 6 — Report". With an AgentTask connector in the session, it offers to save the local SEO report as a note and to create one linked task with one subtask for each of the top 5 fixes, after a search for existing ones and one question to the user. Without a connector the section is skipped. Nothing else was changed or removed for this.
