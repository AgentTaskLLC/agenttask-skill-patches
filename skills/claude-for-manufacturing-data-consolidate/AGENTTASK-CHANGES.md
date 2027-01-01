# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/anthropics/claude-plugins-official (commit c9308d8f85c0), plugin `claude-for-manufacturing`
- Author: Anthropic
- Source: https://github.com/anthropics/claude-plugins-official/tree/c9308d8f85c0dd11919e9c9620743e5246980241/plugins/claude-for-manufacturing/skills/data-consolidate
- Licence: Apache-2.0 (full text in LICENSE-UPSTREAM, copied from `plugins/claude-for-manufacturing/LICENSE`; the plugin has no NOTICE file)
- Date: 2026-12-31

## What was added

- `shared/`: the plugin's shared rules, record formats and plant setup script, copied from the same plugin.
- `skills/`: whole copies of `breakdown-diagnosis`, `custom-connector`, `onboarding`, because this skill or its shared files point to them.
- `skills/`: only the pages that are pointed to, from `daily-production-report`, `supplier-quote-request`.
- Every added file that is not listed below is an unchanged copy.

## What was changed

- `SKILL.md`: paths to the bundled files updated; the AgentTask notice and a short "Files in this copy" note added.
- `reference/join-keys.md`: paths to the bundled files updated.
- `reference/mismatch-classes.md`: paths to the bundled files updated.
- `shared/contracts/README.md`: paths to the bundled files updated.
- `shared/contracts/consolidated-dataset.md`: paths to the bundled files updated.
- `shared/replies.md`: the setup script is called from the top folder of this copy.
- `shared/secret-config.md`: mention of the missing connector file removed.
- `skills/custom-connector/reference/known-systems.md`: says that Fusion must be added by hand (this copy has no connector file) and gives its local address.
- `skills/onboarding/SKILL.md`: no longer says that a connector file comes with it.
- `skills/onboarding/reference/interview.md`: paths to the bundled files updated.

## What this copy can no longer do

- No feature was removed.
- The plugin's connector file for Autodesk Fusion is not included. To use Fusion, add its local address yourself, as `skills/custom-connector/reference/known-systems.md` says.
- The other skills run from the copies in this folder, not as separately installed skills.

## AgentTask step (added 2026-12-31)

One section, "AgentTask (optional)", was added to `SKILL.md`, after "Output". With an AgentTask connector in the session, it offers to save the data quality report as a note and to create one linked task with one subtask for each of the data problems to fix, after a search for existing ones and one question to the user. Without a connector the section is skipped. Nothing else was changed or removed for this.
