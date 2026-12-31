# AgentTask changes

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/anthropics/knowledge-work-plugins
- Source: https://github.com/anthropics/knowledge-work-plugins/tree/cda82fc853026cda5cfac488ea6d931cf5c89859/bio-research/skills/nextflow-development
- Revision copied: cda82fc85302
- Author: Anthropic (anthropics/knowledge-work-plugins)
- Licence: Apache-2.0 (upstream text in LICENSE-UPSTREAM)
- Date of changes: 2026-12-31

## What changed

- SKILL.md: added the one-line AgentTask notice under the front matter.
- SKILL.md, references/installation.md, scripts/check_environment.py: the "download and pipe into the shell" Nextflow install was replaced with a package install, or download, read, then run. Reason: a downloaded script should be seen before it runs.
- SKILL.md and references/installation.md: installs, sudo and user-group changes are shown to the user and wait for a yes.
- LICENSE-UPSTREAM: the repository's licence file, copied unchanged.

## Files edited

- SKILL.md
- references/installation.md
- scripts/check_environment.py

## What this copy can no longer do

- Nothing the original did is lost. Setup takes one more confirmation.
