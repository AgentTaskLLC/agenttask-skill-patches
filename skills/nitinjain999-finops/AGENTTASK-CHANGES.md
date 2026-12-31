# AgentTask changes

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/nitinjain999/platform-skills
- Source: https://github.com/nitinjain999/platform-skills/tree/3a8e52688150d4a6988345abe5491675b5f4f4b2/skills/finops
- Commit: 3a8e52688150
- Licence: Apache-2.0 (see LICENSE-UPSTREAM)
- Date: 2026-12-31

## What was changed

- Added from the same repository revision: `references/finops.md` and `examples/finops/`. The author keeps these at the repository root, so the skill folder alone was incomplete.
- `references/finops.md` and `examples/finops/README.md`: `/platform-skills:finops` is now `/finops`, because this copy is one skill and not the whole plugin. Editorial "full-plugin-only" markers removed.
- Where scripts come from: the steps that looked for the full plugin or asked for a clone of the repository now use the bundled `examples/` folder.
- `estimate` mode: Infracost removed, because it needs an account and an API key and sends resource details to its pricing service. The assistant now estimates from the Terraform plan and public price pages.
- `examples/finops/workflows/infracost.yml` is not included, and its checks removed from `examples/finops/finops-validate.sh` and its row from the example README.
- `SKILL.md`: removed the plugin setting for required tag keys; the skill asks the user instead.
- `SKILL.md`: added one line that the author's other skills are separate and optional.
- `NOTICE`: added, copied from the root of the source repository.
- `SKILL.md`: one line added at the top that says this copy was modified.
- `LICENSE-UPSTREAM` and `AGENTTASK-CHANGES.md`: added.

## What this copy can no longer do

- It does not include the author's other `/platform-skills:` skills that it mentions as next steps.
- It cannot post an automatic cost comment on every pull request.
