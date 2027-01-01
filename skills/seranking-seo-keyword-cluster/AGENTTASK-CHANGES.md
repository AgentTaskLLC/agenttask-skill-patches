# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/seranking/seo-skills
- Source: https://github.com/seranking/seo-skills/tree/a681ed55113e92449fc9328337c8e1ce13509cfa/skills/seo-keyword-cluster
- Author: SE Ranking
- Licence: MIT (see LICENSE-UPSTREAM)
- Date: 2026-12-31

## What changed

- `SKILL.md`: Replaced every SE Ranking connector call with a named input: a file the user uploads, a check by the assistant, or a pasted result. Added a "Where the data comes from" table. Why: the connector needs an SE Ranking account.
- `SKILL.md`: Removed credit checks, cost estimates and rate-limit notes for the vendor services. Why: they no longer apply.
- `SKILL.md`: Removed the link to an example output outside the skill folder. Why: the link did not resolve.
- `references/serp-overlap-methodology.md`: Search results now come from the assistant's web search or pasted results; credit figures removed. Why: the connector needs an SE Ranking account.
- `SKILL.md`: Added the one-line notice at the top.
- Added `LICENSE-UPSTREAM` and this file and `LICENSE-AgriciDaniel.txt` (licence of the project parts of this skill were adapted from).

## What it can no longer do

It cannot look up volume or difficulty by itself, and web-search overlap is an approximation of Google's own ranking.

## AgentTask step (added 2026-12-31)

One section, "AgentTask (optional)", was added to `SKILL.md`, after "Output format". With an AgentTask connector in the session, it offers to save the cluster plan as a note and to create one linked task with one subtask for each of the clusters in the build order, after a search for existing ones and one question to the user. Without a connector the section is skipped. Nothing else was changed or removed for this.
