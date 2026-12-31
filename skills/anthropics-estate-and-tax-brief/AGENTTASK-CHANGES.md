# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/anthropics/claude-for-financial-advisors
- Source: https://github.com/anthropics/claude-for-financial-advisors/tree/15b480ab990c5dca7d026cfde017c7e95f61b974/skills/estate-and-tax-brief
- Licence: Apache-2.0 (full text in LICENSE-UPSTREAM)
- Date: 2026-12-31

## What changed

- `shared/`: two helper instructions, two data-handling rules and the CAIS and Schwab reading notes copied from the same repository; the skill pointed to them but they were not in its folder.
- `SKILL.md`: paths changed to the bundled files; the plugin's named helpers replaced by general subagents that follow the bundled files, or by the assistant itself; added a short "Before You Start".
- `shared/source-extract.md`, `shared/client-data.md`: paths and one command name updated.

## What this copy can no longer do

- Nothing was removed. Wealth.com, Schwab, CRM and similar platforms stay optional and need the adviser's own account.
- The original limited its helpers to certain tools by configuration; here that limit is an instruction only.
