# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/vercel-labs/agent-skills
- Source: https://github.com/vercel-labs/agent-skills/tree/18e8440f8e9eebe072fe1617bf19af957e942a97/skills/writing-guidelines
- Licence: MIT (full text in LICENSE-UPSTREAM, copied from `LICENSE`)
- Date: 2026-12-31

The author does not endorse AgentTask or this copy. Nobody at AgentTask has run this skill or its scripts.

## What changed

- A one-line notice that AgentTask modified the file was added below the front matter of `SKILL.md`.
- The steps that fetched the rules from the web now read the included file.
- Added file: `references/command.md`, unchanged, from https://github.com/vercel-labs/writing-guidelines/blob/83e2316b034cf572400513538e4e4da01c4cc742/command.md

### Files added (1)

Copied from the same repository and commit unless the line says otherwise. A file listed under "Lines changed" was edited after copying.

| File in this copy | Original path |
|---|---|
| `references/command.md` | https://github.com/vercel-labs/writing-guidelines/blob/83e2316b034cf572400513538e4e4da01c4cc742/command.md |

### Lines changed

Line numbers are those of the original file.

`SKILL.md`

- after line 9: the notice line was added
- line 16:

  ````text
  - 1. Fetch the latest guidelines from the source URL below
  + 1. Read the guidelines in `references/command.md`
  ````

- line 18:

  ````text
  - 3. Check against all rules in the fetched guidelines
  + 3. Check against all rules in those guidelines
  ````

- lines 23-29:

  ````text
  - Fetch fresh guidelines before each review:
  - 
  - ```
  - https://raw.githubusercontent.com/vercel-labs/writing-guidelines/main/command.md
  - ```
  - 
  - Use WebFetch to retrieve the latest rules. The fetched content contains all the rules and output format instructions.
  + The rules are in `references/command.md`. They are a fixed copy of the author's `command.md`, not fetched from the web. The file contains all the rules and output format instructions.
  ````

- line 34:

  ````text
  - 1. Fetch guidelines from the source URL above
  + 1. Read the guidelines in `references/command.md`
  ````

- line 36:

  ````text
  - 3. Apply all rules from the fetched guidelines
  + 3. Apply all rules from those guidelines
  ````


`LICENSE-UPSTREAM` and this file were added. Every other file is an unchanged copy.

## What was removed

- The instruction to fetch the newest rules on each run.

## Needs

- Nothing beyond the files you want reviewed.
- LICENSE-UPSTREAM is the licence file of vercel-labs/writing-guidelines. The repository vercel-labs/agent-skills has no licence file of its own; its README says MIT.
