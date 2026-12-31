# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/Jeffallan/claude-skills
- Source: https://github.com/Jeffallan/claude-skills/tree/06f89ecb6b66044e720cc2d8c082546ee1c1e038/plugin/skills/chaos-engineer
- Licence: MIT (full text in LICENSE-UPSTREAM)
- Date: 2026-12-31

## What changed

- `SKILL.md`: added an "Ask First" section (approval for each run, own systems only, no schedules); the "Automate" step became an approved, manually started step.
- `SKILL.md` and `references/chaos-tools.md`: Chaos Monkey examples are off or in dry run until the user approves; the instance-killing shell script asks for a typed yes.
- `references/chaos-tools.md`: weekday timer removed from the CI example; only a manual start with reviewers remains.
- `references/kubernetes-chaos.md`, `references/infrastructure-chaos.md`: example targets changed from production to staging; the ten-minute repeat was removed.

## What this copy can no longer do

- It no longer sets up unattended or timed failure injection.
