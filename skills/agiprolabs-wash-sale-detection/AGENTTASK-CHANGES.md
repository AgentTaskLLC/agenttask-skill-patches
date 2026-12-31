# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/agiprolabs/claude-trading-skills
- Source: https://github.com/agiprolabs/claude-trading-skills/tree/981e1d736cdc02bdc1c55c74ec9224e956414706/skills/wash-sale-detection
- Licence: MIT (full text in LICENSE-UPSTREAM)
- Date: 2026-12-31

## What changed

- `SKILL.md`: description, background and limits rewritten: Section 1091 covers stock and securities, crypto is treated as property, and the 2021 Act changed reporting only. Added a rule to check the current law first.
- `references/planned_features.md`: the same correction in the statute, guidance and effective date sections.
- `scripts/wash_sale_scanner.py`: header, help text and report note corrected. The calculation is unchanged.

## What this copy can no longer do

- It no longer tells crypto traders that their losses are disallowed.
- AgentTask corrected the claim from general knowledge of the statute and Notice 2014-21; it is not a tax opinion.
