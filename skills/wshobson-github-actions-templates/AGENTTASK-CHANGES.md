# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/wshobson/agents
- Source: https://github.com/wshobson/agents/tree/36715e2bc3094d584612ec4cf91d290bfb526ac8/plugins/cicd-automation/skills/github-actions-templates
- Licence: MIT (full text in LICENSE-UPSTREAM)
- Date: 2026-12-31

## What changed

- `SKILL.md`: edited. The "Run Snyk Security Scan" step and its token were removed from the scanning template, which keeps the Trivy step; the line at the top says the copy was modified.
- `LICENSE-UPSTREAM`: added. True copy of the author's licence file (`LICENSE` in the repository).
- `AGENTTASK-CHANGES.md`: added. This list.

## What this copy can no longer do

- The scanning template no longer runs Snyk.

## Left as the author wrote it

- The deploy templates still need your own GitHub, registry, cloud and optional Slack settings.
