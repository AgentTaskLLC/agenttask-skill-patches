# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/Aperivue/medsci-skills
- Source: https://github.com/Aperivue/medsci-skills/tree/fc74a452884872b0e5fb975b4a4b505304cb39b3/skills/define-variables
- Upstream revision copied: fc74a4528848
- Licence: MIT (see LICENSE-UPSTREAM)
- Date: 2026-12-31

## What changed

- shared/search-lit/: pubmed_eutils.sh and parse_pubmed.py copied unchanged from the author's search-lit skill.
- shared/verify-refs/verify_refs.py: copied unchanged from the author's verify-refs skill.
- SKILL.md: Tier 1, 2 and 3 now use these bundled scripts instead of the `/search-lit` and `/verify-refs` skills; a 'Bundled files' section gives the commands.
- templates/variable_operationalization.md: the two checklist lines name the bundled steps.

The licence file, the upstream third-party notices and this file were also added.

## What the skill can no longer do

- Call the author's other MedSci skills, unless those are installed too.

## AgentTask step (added 2026-12-31)

One section, "AgentTask (optional)", was added to `SKILL.md`, after "Output Template". With an AgentTask connector in the session, it offers to save the variable definition table as a note, after a search for an existing note and one question to the user. Without a connector the section is skipped. Nothing else was changed or removed for this.
