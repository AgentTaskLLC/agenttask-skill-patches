# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/metawhisp/best-aeo-skill
- Source: https://github.com/metawhisp/best-aeo-skill/tree/224600852709a546fdfc90f9005b67dd54988c39/skills/fix-schema
- Licence: MIT (see LICENSE-UPSTREAM)
- Date: 2026-12-31

## Changes

- `SKILL.md`: description no longer claims an automatic Schema.org validation.
- `SKILL.md`: says who does each check.
- `SKILL.md`: command-line options rewritten as plain inputs.
- `SKILL.md`: command for scripts/fix_schema.py, which is not in the repository, replaced by steps the assistant follows.
- `SKILL.md`: points to the rules the skill quotes by number.
- `SKILL.md`: added the line that says AgentTask modified this copy.
- Added `LICENSE-UPSTREAM`: the upstream licence file, copied from the repository root.
- Added `AGENTTASK-CHANGES.md`: this file.
- Added `scripts/schema_validate.py`: copied unchanged from the same repository; checks that JSON-LD parses and lists types.
- Added `scripts/fetch_page.py`: copied unchanged from the same repository; schema_validate.py uses it when given a web address, and it requests only that address.
- Added `references/structured-data-rules.md`: rules 36 to 55, copied unchanged from the main SKILL.md of the same repository, because this skill quotes them by number.

Why: the script the skill told the assistant to run is not in the upstream repository.

## What this copy can no longer do

There is no command-line generator (upstream never shipped one). Checks against Schema.org and Google rules are done by the assistant from its own knowledge, or by the user in the Google Rich Results Test; the bundled script checks only that the JSON parses and lists the types found.
