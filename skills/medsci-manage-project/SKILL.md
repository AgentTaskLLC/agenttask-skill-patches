---
name: manage-project
description: Use when managing a manuscript project over time. Scaffolds the project structure, tracks writing progress across phases, maintains project memory files, and generates submission checklists and backwards timelines (commands init, status, sync-memory, checklist, timeline).
metadata:
  triggers: "manage project, project init, project status, submission checklist, project scaffold, create project, new paper project"
---

> Modified by AgentTask on 2026-12-31: an optional AgentTask step was added. See AGENTTASK-CHANGES.md.

# Manage-Project Skill -- Research Project Management

## Commands

### `/manage-project init {name} --type {type} --journal {journal} [--ssot] [--zotero-collection NAME]`

**Parameters:**
- `{name}` -- Project identifier (e.g., `nnunet-skull-fracture`, `rfa-meta-analysis`)
- `--type` -- Paper type: `original | meta | case | animal | technical | ai_validation | letter`
- `--journal` -- Target journal: `RYAI | AJR | Radiology | European_Radiology | KJR | Interventional_Neuroradiology | AJNR | generic`. A project created earlier may store `INSI` as its journal for Interventional Neuroradiology; read that stored value as `Interventional_Neuroradiology` (the profile was renamed because `INSI` is the reviewer-profile stem for Insights into Imaging).
- `--ssot` -- Emit `SSOT.yaml` (schema v1) from `templates/SSOT.yaml.template` instead of legacy `project.yaml`. Required, but not sufficient, for Phase 1C auto-enforce (the PostToolUse verify-refs hook blocks instead of warns): enforce also needs `qc/migration_complete`, which init does not write. After init, run `migrate_project_to_ssot.py --project-root {target_dir} --mark-complete` to validate the SSOT.yaml and write the marker. New projects should pass `--ssot`; legacy in-flight projects stay on `project.yaml` until `/manage-project migrate-ssot` is run.
- `--zotero-collection NAME` -- Optional. Create a Zotero collection via pyzotero and populate `library_id` + `collection_key` in the contract. Requires `ZOTERO_API_KEY` + `ZOTERO_LIBRARY_ID` (optionally `ZOTERO_LIBRARY_TYPE`, default `user`). With pyzotero or the credentials missing, the contract is scaffolded with `library_id: null` / `collection_key: null` and a WARN is printed.

**SSOT template substitutions:** `{{PROJECT_ID}}` → `{name}`; `{{PROJECT_TYPE}}` → the SSOT
`project_type` enum mapped from `--type` (`original → original_research`, `meta → meta_analysis`,
`case → case_report`, `ai_validation → ai_validation`, else `other`). Without
`--zotero-collection`, `library_id` / `collection_key` stay `null` until the owner links an
existing collection.

Run `scripts/init_project.py`:

```bash
python3 "${CLAUDE_SKILL_DIR}/scripts/init_project.py" \
    --name {name} --type {type} --journal {journal} [--ssot] \
    --project-root {target_dir}
```

It writes the contract file (`SSOT.yaml` with `--ssot`, else legacy `project.yaml`), the
directory scaffold, the minimal stubs `scripts/validate_project_contract.py` requires
(`manuscript/index.qmd`, `artifact_manifest.json`, `qc/status.json`), the memory-file stubs,
and `project_state.json`. **`qc/migration_complete` is NOT written by init** — that marker belongs
to the migrate script. For an `--ssot` project, run it with `--mark-complete` (no project.yaml
needed): it validates the existing SSOT.yaml and writes the marker only on PASS. Until then the
reference hook stays in warn mode.

**Do not hand-build the scaffold.** The script is the source of truth for the tree and for
`project_state.json`; a hand-built one drifts from what the contract validator expects. Read
`${CLAUDE_SKILL_DIR}/references/init_scaffold.md` only when you need to know where a scaffolded
file lands or what a `project_state.json` field means.

After the script, copy the matching reporting-guideline checklist from
`${CLAUDE_SKILL_DIR}/../check-reporting/references/checklists/` into `references/checklist_{GUIDELINE}.md`.

### `/manage-project migrate-ssot [--no-mark-complete]`

Converts a legacy `project.yaml` project into SSOT.yaml form and, by default, touches `qc/migration_complete` so Phase 1C `auto` mode switches from `warn` to `enforce`.
On an SSOT-native project (SSOT.yaml present, no project.yaml — e.g. `init --ssot`) there is nothing
to convert: `--mark-complete` validates the existing SSOT.yaml and writes the marker on PASS;
SSOT.yaml is not rewritten.

```bash
python3 "${CLAUDE_SKILL_DIR}/scripts/migrate_project_to_ssot.py" \
    --project-root . --write --mark-complete
```

- `--no-mark-complete`: run with `--write` only. Use it when the project still has open QC failures — enforcement is deferred until the migration is validated.
- The migrate script refuses to touch `qc/migration_complete` unless the generated SSOT.yaml passes `validate_project_contract.py` AND `contract_mode=ssot`. Do not `touch qc/migration_complete` manually.

Re-run after resolving failures; the script is idempotent.

### `/manage-project status`

Report current progress: read `project_state.json`, scan the existing files, and check whether the
project memory files are present and aligned. Take word-count limits from the target journal's
profile, `${CLAUDE_SKILL_DIR}/../write-paper/references/journal_profiles/{JOURNAL}.md`, not from
memory. Lay the report out as in `${CLAUDE_SKILL_DIR}/references/status_output_format.md`.

### `/manage-project sync-memory`

Audit and refresh the project memory files:
- check for `PROJECT.md`, `STATUS.md`, `CLAIMS.md`, `DATA_DICTIONARY.md`, `ANALYSIS_PLAN.md`, `REVIEW_LOG.md`
- identify stale or contradictory project metadata
- propose the minimum files to create or update; create them from `${CLAUDE_SKILL_DIR}/references/scaffold_templates.md`
- align `project_state.json` with the current manuscript phase

### `/manage-project checklist`

Read the pre-submission checklist from `${CLAUDE_SKILL_DIR}/references/pre_submission_checklist.md`
and write it to `submission/pre_submission_checklist.md`. Then recommend `/self-review` (manuscript
quality gate), `/verify-refs` (citation verification) and AI pattern removal (`/write-paper` Phase 7).

### `/manage-project timeline {submission_date}`

Generate a backwards timeline from the submission date, in the layout of
`${CLAUDE_SKILL_DIR}/references/timeline_example.md`.

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `list_task_groups`, `create_task` and `create_subtask`. Tool
names may carry a prefix. If there is no such connector, skip this section
silently and work exactly as the rest of this skill says.

**When:** only for the `checklist` and `timeline` commands, after the
pre-submission checklist has been written or the backwards timeline has been
shown to the user. The other commands (init, migrate-ssot, status,
sync-memory) don't use this step, and `project_state.json` stays the
project's own record of its phase.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a task that already covers the submission checklist or timeline. If there
   is one, show it and offer to reuse it.
2. **Ask once, before the first write,** in two or three lines: that you can
   create one task for the submission checklist or timeline with one subtask
   for each of the checklist items or timeline steps, how many there are,
   and the space and group (`list_spaces`, `list_task_groups`; suggest one,
   let the user pick). If the user already answered the AgentTask question
   for this job earlier in this session, use that answer and don't ask
   again. If they say no, go on without AgentTask and don't ask again.
3. **After their yes, create it** (`create_task`, then `create_subtask` for
   each of the checklist items or timeline steps, in the order and with the
   titles used in the submission checklist or timeline). Put one sentence on
   the goal in the task description, and where the full text is. When
   reusing a task, add only the subtasks it lacks and keep what is already
   written there.
4. **Leave everything open.** Don't assign, start or close anything: the
   user and their team decide who does what.
5. **Say what was created or reused,** with its code or link.

Never put secrets, keys or private customer data in a note, task or comment.
This step changes nothing else in this skill: it comes after the skill's own
result and does not replace any file or message the skill asks for. If a
call to AgentTask fails, say so in one line and carry on.

---

## Project State Conventions

**Phase numbers:**
- 0 = Init (scaffold created)
- 1 = Outline approved
- 2 = Table/Figure shells approved
- 3 = Methods (critic >= 85)
- 4 = Results (critic >= 85)
- 5 = Discussion (critic >= 85)
- 6 = Introduction + Abstract (critic >= 85)
- 7 = Polish complete (AI pattern removal + checklist + self-review >= 80)

**Phase status values:** `pending | in_progress | complete | blocked`
