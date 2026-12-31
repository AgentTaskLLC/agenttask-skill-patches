# What AgentTask changed

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/anthropics/knowledge-work-plugins (author: Anthropic)
- Source: https://github.com/anthropics/knowledge-work-plugins/tree/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/build-connector
- Revision copied: cda82fc853026cda5cfac488ea6d931cf5c89859
- Licence: Apache-2.0 (upstream licence file copied as LICENSE-UPSTREAM; the repository has no NOTICE file)
- Date of the changes: 2026-12-31

## Changes

- `reference/use-zapier.md`: deleted. Its only job was the Zapier connection, which needs a separate and possibly paid account.
- `SKILL.md`: removed the Zapier path from the description, Steps 2 and 3, the rules and the file list. When no connector exists, the skill now goes to a scheduled or manual export.
- `SKILL.md`, Step 5: removed the instruction to update a file in another skill (`smb-router`) that is not in this folder.
- `reference/discovery.md`: removed the Zapier search section, renumbered the rest and changed the examples.
- `reference/paths.md`: removed the Zapier section and renumbered the rest.
- `reference/gotchas.md`: removed the Zapier bill section and Zapier wording in two examples.
- `bundle/shared/`: added the shared rule files the skill points to, from the same repository and revision. In `connector-neutrality.md` the Zapier sentence was removed. In `currency-and-locale.md` a pointer to a file of the separate `smb-onboard` skill now names the skill only.
- `SKILL.md`: added the one-line AgentTask notice under the front matter.

## What the skill can no longer do

- Give live access to a tool that has no connector in the directory. For those tools it offers an export instead.

## Left as the author wrote it

- The lookup of a product name in the public MCP registry (no account needed).
