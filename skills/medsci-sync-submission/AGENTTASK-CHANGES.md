# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/Aperivue/medsci-skills
- Source: https://github.com/Aperivue/medsci-skills/tree/fc74a452884872b0e5fb975b4a4b505304cb39b3/skills/sync-submission
- Upstream revision copied: fc74a4528848
- Licence: MIT (see LICENSE-UPSTREAM)
- Date: 2026-12-31

## What changed

- shared/verify-refs/, shared/write-paper/, shared/manage-refs/, shared/make-figures/, shared/find-journal/: five check or export scripts and two sets of journal profiles copied unchanged from the author's other skills.
- scripts/preflight_gate.py: script paths now point inside this folder; no check was changed.
- SKILL.md: `/verify-refs`, the figure export and the journal-profile paths now point to the bundled files; the user is asked before Pillow is installed; a 'Bundled files' section was added.
- scripts/portal_mirror_challenge/verify.sh: one path corrected.
- tests/ and their lines in skill.yml: removed, because the author's tests need the full repository layout.

The licence file, the upstream third-party notices and this file were also added.

## What the skill can no longer do

- Call the author's other MedSci skills, unless those are installed too.

## AgentTask step (added 2026-12-31)

One section, "AgentTask (optional)", was added to `SKILL.md`, after "Phase 10 — Marked (tracked-changes) manuscript for a revision round". With an AgentTask connector in the session, it offers to save the submission audit as a note and to create one linked task with one subtask for each of the open blockers and warnings, after a search for existing ones and one question to the user. Without a connector the section is skipped. Nothing else was changed or removed for this.
