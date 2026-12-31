# What AgentTask changed

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/openai/skills
- Source: https://github.com/openai/skills/tree/49f948faa9258a0c61caceaf225e179651397431/skills/.system/imagegen
- Mirrored revision: 49f948faa925
- Licence: Apache-2.0 (copied from `skills/.system/imagegen/LICENSE.txt` as LICENSE-UPSTREAM)
- Date of changes: 2026-12-31

## Changes

- `scripts/image_gen.py`, `references/cli.md`, `references/image-api.md`, `references/codex-network.md`: deleted. They only served the OpenAI API route.
- `agents/openai.yaml`: deleted. It was a listing file for Codex that described the removed route.
- `SKILL.md`: removed the two modes, the API key steps, the package install and the Codex-only file paths. It now uses the image tool the assistant already has, or hands the user a finished prompt.
- `references/prompting.md` and `references/sample-prompts.md`: removed the lines about the API route. The prompt advice is unchanged.
- `SKILL.md`: added the one-line notice at the top.
- Added `LICENSE-UPSTREAM` and this file.

## What this copy can no longer do

- It cannot create an image unless the assistant has its own image tool.
- Masks, quality levels, output format options and batch files from the OpenAI API route are gone.
