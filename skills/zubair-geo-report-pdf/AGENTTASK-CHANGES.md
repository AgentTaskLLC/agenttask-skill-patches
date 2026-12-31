# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/zubair-trabzada/geo-seo-claude
- Source: https://github.com/zubair-trabzada/geo-seo-claude/tree/989cae01e8ebbc42a9ec798eb9e7cb423f5ec89c/skills/geo-report-pdf
- Licence: MIT (the author's licence is in LICENSE-UPSTREAM)
- Date: 2026-12-31

## What was changed

- SKILL.md: paths now point to `templates/` in this folder.
- SKILL.md: removed the Chrome option that switches the browser's sandbox off.
- SKILL.md: asks before installing pandoc; says the Chrome path is for a Mac; says any Markdown audit with the same header lines can be used, because the `geo` skill is separate.
- templates/geo-report-template.html: added from the author's `templates/` at the same revision, unchanged.
- templates/geo-report-style.css: added from the same place; the line that loaded Inter and JetBrains Mono from Google's font server was removed, so system fonts are used.

## What this copy can no longer do

- The PDF does not use the author's web fonts unless they are installed on the computer.
- It does not make the audit itself.
