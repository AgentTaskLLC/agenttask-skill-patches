# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/seranking/seo-skills
- Source: https://github.com/seranking/seo-skills/tree/a681ed55113e92449fc9328337c8e1ce13509cfa/skills/seo-drift
- Author: SE Ranking
- Licence: MIT (see LICENSE-UPSTREAM)
- Date: 2026-12-31

## What changed

- `SKILL.md`: Replaced every SE Ranking connector call with a named input: a file the user uploads, a check by the assistant, or a pasted result. Added a "Where the data comes from" table. Why: the connector needs an SE Ranking account.
- `SKILL.md`: Removed credit checks, cost estimates and rate-limit notes for the vendor services. Why: they no longer apply.
- `SKILL.md`: Replaced Firecrawl page reading with fetching the public page source directly, or pasted View Source. Why: Firecrawl is a separate paid service.
- `SKILL.md`: Removed the optional steps that ran Google scripts kept outside the skill folder. Why: those scripts are not part of this skill.
- `SKILL.md`: Removed the link to an example output outside the skill folder. Why: the link did not resolve.
- `references/drift-thresholds.md`: Removed the two sections that depended on Google scripts outside the folder. Why: those scripts are not part of this skill.
- `SKILL.md`: Added the one-line notice at the top.
- Added `LICENSE-UPSTREAM` and this file and `LICENSE-AgriciDaniel.txt` (licence of the project parts of this skill were adapted from).

## What it can no longer do

It cannot fetch authority, traffic, keyword or backlink figures by itself; page checks still run directly.

## AgentTask step (added 2026-12-31)

One section, "AgentTask (optional)", was added to `SKILL.md`, after "Output format". With an AgentTask connector in the session, it offers to save the drift report as a note and to create one linked task with one subtask for each of the findings to investigate, after a search for existing ones and one question to the user. Without a connector the section is skipped. Nothing else was changed or removed for this.
