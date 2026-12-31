# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/virgiliojr94/book-to-skill
- Source: https://github.com/virgiliojr94/book-to-skill/tree/9b81bceb3ea9637e1aaadc600957753a462c0054
- Licence: MIT (full text in LICENSE-UPSTREAM)
- Date of changes: 2026-12-31

## What was changed

- `references/search-and-read.md` and `book_to_skill/remote/`: deleted. They covered finding and reading books through an outside service such as libgen-mcp.
- `SKILL.md`: search mode and its setup steps removed; installing Python packages now needs the user's agreement each time.
- `GENERATION.md`: Step 11, which published the result to GitHub, removed, with the two other mentions of it and the "Share this skill" lines of the final report.
- Development files left out: tests, docs site, evals, distribution, CI files, README, changelog and contributor pages. `pyproject.toml` no longer names the README.
- The local extraction, checking and scanning scripts are unchanged.
- `SKILL.md`: one line added at the top that says this copy was modified.
- `LICENSE-UPSTREAM` and `AGENTTASK-CHANGES.md`: added.

## What this copy can no longer do

- Search for or read a book online.
- Publish the generated skill to GitHub.

The edited files were checked by reading them and, for Python, by parsing them. The scripts were not run.
