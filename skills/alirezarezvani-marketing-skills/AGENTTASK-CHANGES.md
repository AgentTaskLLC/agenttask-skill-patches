# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/alirezarezvani/claude-skills
- Source: https://github.com/alirezarezvani/claude-skills/tree/40b19f35dbeb989f87fae219f700cbc7af635a61/marketing-skill/skills/marketing-skills
- Licence: MIT (full text in LICENSE-UPSTREAM)
- Date: 2026-12-31

## What changed

- `shared/`: 50 marketing skills copied from `marketing-skill/` in the same repository, because the index was empty without them. The deprecated `content-creator` redirect was left out.
- `SKILL.md`: paths and counts updated; 5 skills that were in the repository but not in the table were added to it.
- `shared/youtube-full/SKILL.md`: the optional paid transcript service (TranscriptAPI) removed; the open-source tools stay.
- `shared/`: path references updated in 3 files.

## What this copy can no longer do

- No hosted transcript service when YouTube blocks requests from the user's network.
- Some included skills check pages or search engines the user names; that is their purpose and was not changed.
