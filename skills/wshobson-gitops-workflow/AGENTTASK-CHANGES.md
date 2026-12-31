# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/wshobson/agents
- Source: https://github.com/wshobson/agents/tree/36715e2bc3094d584612ec4cf91d290bfb526ac8/plugins/kubernetes-operations/skills/gitops-workflow
- Licence: MIT (full text in LICENSE-UPSTREAM)
- Date of changes: 2026-12-31

## What was changed

- `SKILL.md`: added a short section that asks for a yes before any cluster change.
- `SKILL.md`: the example application and Flux kustomization no longer prune or self-heal by default; `--prune` and `--force` commands carry a note.
- `references/argocd-setup.md`: the password and token was taken out of the command line; the admin password step is left to the user.
- `references/sync-policies.md`: note added above the automated policy.
- `SKILL.md`: links to two other skills removed.
- `SKILL.md`: one line added at the top that says this copy was modified.
- `LICENSE-UPSTREAM` and `AGENTTASK-CHANGES.md`: added.

## What this copy can no longer do

- Nothing in the method was removed. Automatic sync, prune and self-heal are still described for users who choose them.

The edited files were checked by reading them and, for Python, by parsing them. The scripts were not run.
