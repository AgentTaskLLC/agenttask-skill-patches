# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/AgriciDaniel/claude-ads
- Source: https://github.com/AgriciDaniel/claude-ads/tree/660b53340df3a0fb58347d3b4ea5bd4feff3145b/plugins/paid-ads/skills/ads-launch
- Upstream revision copied: 660b53340df3
- Licence: MIT (see LICENSE-UPSTREAM)
- Date: 2026-12-31

## What changed

- shared/claude_ads_core/ and shared/control-plane/: copied unchanged from the author's repository, so the `claude-ads-core` commands work without the author's installer.
- SKILL.md: added a note that no platform adapter is included, so an approved plan is applied by the owner or through a connection the user already set up.
- shared/references/mutation-gate.md: the approval rules, copied word for word from the author's main 'ads' skill, which this skill refers to.
- SKILL.md: added a 'Bundled files' section with the command to run, and a pointer to `shared/references/mutation-gate.md`.
- SKILL.md: added the one-line AgentTask notice under the front matter. No text of the author was removed.

The licence file, the upstream third-party notices and this file were also added.

## What the skill can no longer do

- Hand work over to the author's other `ads-*` skills, unless those are installed too.
- Use the author's managed installer, command menu or cockpit.
- Nothing else is lost: the author's repository has no live write adapter either, so account changes were always outside the program.

## AgentTask step (added 2026-12-31)

One section, "AgentTask (optional)", was added to `SKILL.md`, after "Campaign Launch". With an AgentTask connector in the session, it offers to save the launch plan as a note and to create one linked task with one subtask for each of the changes to apply, after a search for existing ones and one question to the user. It tells the user that the results can hold personal, legal or financial details. Without a connector the section is skipped. Nothing else was changed or removed for this.
