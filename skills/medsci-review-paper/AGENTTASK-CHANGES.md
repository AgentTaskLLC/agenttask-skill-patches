# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/Aperivue/medsci-skills
- Source: https://github.com/Aperivue/medsci-skills/tree/fc74a452884872b0e5fb975b4a4b505304cb39b3/skills/review-paper
- Upstream revision copied: fc74a4528848
- Licence: MIT (see LICENSE-UPSTREAM)
- Date: 2026-12-31

## What changed

- shared/search-lit/: pubmed_eutils.sh and parse_pubmed.py copied unchanged from the author's search-lit skill.
- shared/verify-refs/verify_refs.py: copied unchanged from the author's verify-refs skill.
- shared/self-review/narrative_review.md and scoping_review.md, shared/check-reporting/PRISMA_2020.md: copied unchanged from the author's self-review and check-reporting skills.
- SKILL.md, Steps 1, 3 and 4: the quality checks run from this folder; the companion skills are optional. The numeric 'humanize density' limit was removed from the final gate, because it needs a separate skill.
- references/macro_skeleton.md: the checklist path was corrected.
- tests/: removed, because the author's test needs the full repository layout.
- SKILL.md: added a 'Bundled files' section.

The licence file, the upstream third-party notices and this file were also added.

## What the skill can no longer do

- Measure writing-pattern density, or run the author's automated reporting audit, unless those skills are installed.
- Supply the PRISMA-ScR checklist text; use the official checklist.

## AgentTask step (added 2026-12-31)

One section, "AgentTask (optional)", was added to `SKILL.md`, after "Step 4 — QC pass". With an AgentTask connector in the session, it offers to create one task for the review article QC list with one subtask for each of the open gaps, after a search for an existing task and one question to the user. Without a connector the section is skipped. Nothing else was changed or removed for this.
