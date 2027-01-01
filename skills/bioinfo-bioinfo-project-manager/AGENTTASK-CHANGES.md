# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/harshameghadri/claude-bioinfo-skills
- Source: https://github.com/harshameghadri/claude-bioinfo-skills/tree/a21245202d18163d4f0ce5a57702d36ff69c1721/skills/bioinfo-project-manager
- Licence: Apache-2.0 (full text in LICENSE-UPSTREAM)
- Date: 2026-12-31

## What changed

- `SKILL.md`: edited. The Notion journal in the description, the setup steps, Phase 4, step 5.4 and the core principles became a Markdown file, `docs/project_journal.md`, which is committed with each checkpoint; the line at the top says the copy was modified.
- `references/folder-structure.md`: edited. The journal file was added to the folder drawing.
- `references/templates.md`: edited. Three template lines that named Notion now name the journal file.
- `LICENSE-UPSTREAM`: added. True copy of the author's licence file (`LICENSE` in the repository).
- `AGENTTASK-CHANGES.md`: added. This list.

## What this copy can no longer do

- It no longer creates or updates pages in Notion.

## Left as the author wrote it

- The journal is committed to Git with the project, so it becomes public if you push the project to a public repository.
- Google Cloud Storage is still named as an optional place for large files. The skill only records its address.

## AgentTask step (added 2026-12-31)

One section, "AgentTask (optional)", was added to `SKILL.md`, after "PHASE 5 — Analytical Checkpoint Protocol". With an AgentTask connector in the session, it offers to save the checkpoint decision log as a note, after a search for an existing note and one question to the user. Without a connector the section is skipped. Nothing else was changed or removed for this.
