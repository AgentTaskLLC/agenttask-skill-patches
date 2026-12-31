# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/anthropics/claude-plugins-official (commit c9308d8f85c0), plugin `claude-for-manufacturing`
- Author: Anthropic
- Source: https://github.com/anthropics/claude-plugins-official/tree/c9308d8f85c0dd11919e9c9620743e5246980241/plugins/claude-for-manufacturing/skills/daily-production-report
- Licence: Apache-2.0 (full text in LICENSE-UPSTREAM, copied from `plugins/claude-for-manufacturing/LICENSE`; the plugin has no NOTICE file)
- Date: 2026-12-31

## What was added

- `shared/`: the plugin's shared rules, record formats and plant setup script, copied from the same plugin.
- `skills/`: whole copies of `breakdown-diagnosis`, `custom-connector`, `data-consolidate`, `onboarding`, because this skill or its shared files point to them.
- `skills/`: only the pages that are pointed to, from `morning-plant-pulse`, `supplier-quote-request`.
- Every added file that is not listed below is an unchanged copy.

## What was changed

- `SKILL.md`: paths to the bundled files updated; the AgentTask notice and a short "Files in this copy" note added.
- `reference/floor-schematic.md`: paths to the bundled files updated.
- `reference/oee.md`: paths to the bundled files updated.
- `reference/reschedule-scope.md`: paths to the bundled files updated.
- `shared/artifact-style.md`: paths to the bundled files updated.
- `shared/contracts/pulse-day-record.md`: paths to the bundled files updated.
- `shared/replies.md`: the setup script is called from the top folder of this copy.
- `shared/secret-config.md`: mention of the missing connector file removed.
- `skills/custom-connector/reference/known-systems.md`: says that Fusion must be added by hand (this copy has no connector file) and gives its local address.
- `skills/morning-plant-pulse/reference/operations-dashboard.md`: paths to the bundled files updated.
- `skills/morning-plant-pulse/reference/short-page.md`: paths to the bundled files updated.
- `skills/onboarding/SKILL.md`: no longer says that a connector file comes with it.

## What this copy can no longer do

- No feature was removed.
- The plugin's connector file for Autodesk Fusion is not included. To use Fusion, add its local address yourself, as `skills/custom-connector/reference/known-systems.md` says.
- The other skills run from the copies in this folder, not as separately installed skills.
