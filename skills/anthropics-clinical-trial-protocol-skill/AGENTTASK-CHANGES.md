# What AgentTask changed

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/anthropics/life-sciences
- Source: https://github.com/anthropics/life-sciences/tree/b39023a486b5b8ae97a5aa4cc2913dd6d5a3951c/clinical-trial-protocol-skill
- Licence: Apache-2.0 (LICENSE-UPSTREAM, copied from the skill's own folder (the repository has no licence file at its root))
- Date of the changes: 2026-12-31

## Changes

- `SKILL.md`, "Prerequisites": the required clinical trials extension (an MCP server installed from a file that is not in the folder) was removed. Similar trials now come from the public ClinicalTrials.gov pages or from a user export.
- `SKILL.md`, "Error Handling": the skill no longer stops when the extension is missing. It asks for an export or pasted pages.
- `SKILL.md`: the package install now asks the user first, and one wrong file name in the folder listing was corrected.
- `references/01-research-protocols.md`: the extension was removed from the needs, and Steps 3 and 4 now use the public site.
- `README.md`: the requirements list matches the change.
- `requirements.txt`: added. The author's install command names it but it was missing; it holds the two packages and versions that `SKILL.md` lists.
- `SKILL.md`: one line added at the top that says this copy was modified.
- `LICENSE-UPSTREAM` and `AGENTTASK-CHANGES.md`: added.

## What this copy can no longer do

- It cannot query the trial registry through a dedicated extension, so a search covers fewer trials and takes longer.

## AgentTask step (added 2026-12-31)

One section, "AgentTask (optional)", was added to `SKILL.md`, after "Execution Flow". With an AgentTask connector in the session, it offers to save the research summary or the protocol's final summary as a note, after a search for an existing note and one question to the user. Without a connector the section is skipped. Nothing else was changed or removed for this.
