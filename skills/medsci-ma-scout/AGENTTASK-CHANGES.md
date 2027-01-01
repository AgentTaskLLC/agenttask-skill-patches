# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/Aperivue/medsci-skills
- Source: https://github.com/Aperivue/medsci-skills/tree/fc74a452884872b0e5fb975b4a4b505304cb39b3/skills/ma-scout
- Upstream revision copied: fc74a4528848
- Licence: MIT (see LICENSE-UPSTREAM)
- Date: 2026-12-31

## What changed

- shared/search-lit/: pubmed_eutils.sh and parse_pubmed.py copied unchanged from the author's search-lit skill.
- SKILL.md, steps 2b, 2c, 2d, 2h, 1c and 1d and the quality gate: removed the Consensus, Scholar Gateway and bioRxiv connector calls, which need accounts or connectors; the assistant's web search does the same step.
- SKILL.md and references/topic_discovery_heuristics.md: PubMed scripts run from this folder instead of from another skill's folder.
- references/project_readme_template.md and project_readme_template_ko.md: the source checklist names web search instead of the removed services.
- tests/test_esearch_count_and_prospero.sh: one path corrected.
- SKILL.md: added a 'Bundled files' section.

The licence file, the upstream third-party notices and this file were also added.

## What the skill can no longer do

- Search Consensus or Scholar Gateway; citation-ranked semantic search is replaced by ordinary web search and may find fewer papers.
- Call the author's other MedSci skills, unless those are installed too.

## AgentTask step (added 2026-12-31)

One section, "AgentTask (optional)", was added to `SKILL.md`, after "Phase 6: Pre-Proposal Pipeline (Post-Scout)". With an AgentTask connector in the session, it offers to save the ranked meta-analysis topic list as a note, after a search for an existing note and one question to the user. Without a connector the section is skipped. Nothing else was changed or removed for this.
