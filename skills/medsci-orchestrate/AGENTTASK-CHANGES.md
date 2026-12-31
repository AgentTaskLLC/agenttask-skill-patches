# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/Aperivue/medsci-skills
- Source: https://github.com/Aperivue/medsci-skills/tree/fc74a452884872b0e5fb975b4a4b505304cb39b3/skills/orchestrate
- Upstream revision copied: fc74a4528848
- Licence: MIT (see LICENSE-UPSTREAM)
- Date: 2026-12-31

## What changed

- SKILL.md, introduction: added that the named skills are separate, that missing ones are listed first, and that the user chooses to add, replace or skip each one. The `--e2e` mode stops for that choice.
- skill.yml: removed two script paths that exist only in the author's full repository, and matched one line to the new rule.
- tests/: removed, because the author's test needs the full repository layout.

The licence file, the upstream third-party notices and this file were also added.

## What the skill can no longer do

- Nothing was taken out of the routing itself. As with the original, the full chains need the author's other skills to be installed.
