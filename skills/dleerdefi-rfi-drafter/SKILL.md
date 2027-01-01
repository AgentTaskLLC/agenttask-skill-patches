---
name: rfi-drafter
description: >
  Draft RFIs and manage the ambient issue registry. Reviews issues surfaced
  by other skills, escalates to formal RFIs. Triggers: 'draft RFI', 'write
  RFI', 'drawing conflict', 'review issues', 'issue queue'.
argument-hint: "[issue id or description of the conflict]"
disable-model-invocation: true
---

> Modified by AgentTask on 2026-12-31: the plugin's shared tools are now included, and sending data to AgentCM was removed. See AGENTTASK-CHANGES.md.

How to read this copy: `${CLAUDE_SKILL_DIR}` is the folder that holds this file, and the author's shared tools and reference files are in its `shared/` folder. Before the first script runs, ask the user whether the Python packages in `shared/requirements.txt` may be installed; after a yes, run that first command with `CONSTRUCTION_SKILLS_BOOTSTRAP=1` in front. The rules of the author's `construction-guide` skill are in `shared/reference/construction-guide.md`: read it before opening drawings or specifications. Other skills named here (such as `sheet-splitter`, `spec-splitter`, `code-researcher`) are the author's separate skills: use one if it is installed, otherwise do that step by hand and say so.

# RFI Drafter

## Purpose

Two responsibilities: (1) draft formal RFIs from identified issues, and
(2) manage the issue detection registry where potential problems surface
during other skill workflows. Detection is ambient. Drafting is user-
triggered. No RFI is ever created without explicit user instruction.

**Design**: RIGID output format and quality checks. GUIDED research
sequence before drafting. FLEXIBLE across any trade, CSI division, or
document conflict type.

Does NOT: autonomously discover issues and write RFIs, send RFIs
without user review, or determine whether an issue is actually an
error vs. intentional design.

## Allowed Scripts

**Allowed scripts — exhaustive list.** Only execute these scripts during this skill:
- `${CLAUDE_SKILL_DIR}/scripts/rfi_export.py` — export the RFI to .docx, from the firm's template or in the generic format
- `${CLAUDE_SKILL_DIR}/shared/scripts/docx_text.py` — read a .docx template's paragraphs and tables to map its fields (Step 0)
- `${CLAUDE_SKILL_DIR}/shared/scripts/issue_manager.py` — manage the ambient issue registry in `.construction/skills/issues/` (read, write, escalate)
- `${CLAUDE_SKILL_DIR}/shared/scripts/pdf/rasterize_page.py` — rasterize a drawing page for vision reading
- `${CLAUDE_SKILL_DIR}/shared/scripts/pdf/crop_region.py` — crop a region of a rasterized sheet for targeted reading
- `${CLAUDE_SKILL_DIR}/shared/scripts/corrections_append.py` — AgentCM mode: record a correction of AgentCM's data (`${CLAUDE_SKILL_DIR}/shared/reference/agentcm-mode.md`)

Run every script through `${CLAUDE_SKILL_DIR}/shared/bin/construction-python`, which
selects the toolkit's Python on Windows, macOS and Linux. Never call bare `python`.

Do NOT create custom scripts during execution. All output goes through the scripts above.

---

## Mode 1: User-Initiated RFI Drafting

The user identifies an issue and instructs Claude to draft an RFI.
This is the primary workflow — a 30-minute task compressed to minutes.

### Step 0: Gather RFI Template (first RFI per project)

Before the first RFI, ask the user for their firm's RFI form template.
Construction teams have a branded template they use for all official
RFIs — the output MUST match their format exactly.

**If .docx template provided:**
1. Read it with `docx_text.py` to find the field locations (table cells,
   placeholders like `[PROJECT NAME]`); never with python-docx code of your own
2. Build a field mapping JSON linking each RFI data field to its
   location in the template
3. Store mapping at `.construction/skills/rfi-drafter/rfi_template_map.json`, with the template's path

**If PDF template provided:**
1. Rasterize each page at 200 DPI
2. Read with vision to understand field layout and structure
3. Build the mapping JSON from visual analysis
4. Store at `.construction/skills/rfi-drafter/rfi_template_map.json`

**If no template available:**
Fall back to the generic format built into `rfi_export.py`. Inform
the user that providing their template is recommended for production
RFIs.

On subsequent RFIs, reuse the stored mapping. If the template file is
newer than the mapping (`ls -l` both), re-map.

### Step 1: Understand the Issue

Gather from the user (or from an issue registry record if escalating):
- **What**: the conflict, ambiguity, or missing information
- **Where**: sheet number(s), grid location, room/area, detail ref
- **Between what**: which documents disagree (plan vs detail, arch vs
  structural, drawing vs spec, etc.)

If the user's description is vague, ask clarifying questions. Never
draft from ambiguous input — an RFI that doesn't clearly state the
problem wastes everyone's time.

### Step 2: Research Context

Before drafting, systematically gather evidence. Read
`references/research-checklist.md` for the full checklist.

**Minimum research before any RFI:**
1. Read the specific area on the source sheet(s)
2. Check related details/sections for the same condition
3. Check the relevant spec section for requirements
4. Check if general notes address the condition
5. Check addenda and ASIs for superseding changes
6. Check existing RFI log for duplicates (if available)

Read the sheet by rasterizing it and cropping to the conflict zone (the
`${CLAUDE_SKILL_DIR}/shared` paths below are substituted only here in SKILL.md,
not in the reference files):
```bash
mkdir -p ".construction/skills/rfi-drafter/pages"
"${CLAUDE_SKILL_DIR}/shared/bin/construction-python" "${CLAUDE_SKILL_DIR}/shared/scripts/pdf/rasterize_page.py" "{pdf}" {page} --dpi 200 --output ".construction/skills/rfi-drafter/pages/page.png"
"${CLAUDE_SKILL_DIR}/shared/bin/construction-python" "${CLAUDE_SKILL_DIR}/shared/scripts/pdf/crop_region.py" ".construction/skills/rfi-drafter/pages/page.png" --box x1,y1,x2,y2 --normalized --output ".construction/skills/rfi-drafter/pages/conflict_area.png"
```
Page images are working data: run these from the project folder and keep them under `.construction/skills/rfi-drafter/pages/`, never in the project root, never in `/tmp` or any other folder outside the project.

`{page}` is 1-based: `1` for a split sheet PDF, `page_index + 1` for a page in a
bound set (sheet_index.yaml counts `page_index` from 0). The box is 0–1
fractions of the page.

First read `.construction/project.yaml`: present and readable means AgentCM
manages the folder. A listing that shows the file does not decide it: read it.
In AgentCM mode, read its files for cross-references to the affected area. See
`references/research-checklist.md` for which files, and follow
`${CLAUDE_SKILL_DIR}/shared/reference/agentcm-mode.md` (which source wins, missing files,
drawings through `crop.sh`, corrections of AgentCM's data).

If research reveals the issue is already resolved (by addendum, ASI,
or existing RFI response), inform the user — no RFI needed.

### Step 3: Draft the RFI

Use the format in `references/rfi-format.md`. Every RFI must include:
- Project identification (name, number, RFI number)
- Addressee (the design professional who owns the document)
- Specific drawing/spec references with grid locations
- Clear description of the issue
- Suggested resolution (always — accelerates response)
- Schedule impact statement
- Attachment list

Read `references/rfi-format.md` for the full template, field-by-field
guidance, and an example RFI.

### Step 4: Quality Check

Before presenting to user, verify against the checklist in
`references/quality-checks.md`. Key gates:
- Specific sheet numbers and grid locations cited (never "the plan")
- Issue clearly described (a stranger could understand it)
- Suggested resolution provided
- Schedule impact stated with a needed-by date
- Spec section referenced if applicable
- No duplicate of an existing RFI
- Addressee is the correct design professional for this scope

### Step 5: Present for Review

Present the draft RFI to the user in conversation. The user may:
- **Approve and export** — populate their template and generate .docx
- **Edit and refine** — iterate on language, add context
- **Reject** — issue isn't actually an issue
- **Defer** — log it back to the issue registry for later

**On export**, write the RFI data with the Write tool to `.construction/skills/rfi-drafter/rfi_draft.json` (working data, never the project root), then invoke from the project folder; the .docx is the deliverable and goes in the project root (or the folder the PE names), never under `.construction/`:
```bash
# Template mode (preferred — matches firm's format):
"${CLAUDE_SKILL_DIR}/shared/bin/construction-python" "${CLAUDE_SKILL_DIR}/scripts/rfi_export.py" \
  --template "path/to/firm_rfi_form.docx" \
  --mapping .construction/skills/rfi-drafter/rfi_template_map.json \
  --data .construction/skills/rfi-drafter/rfi_draft.json \
  --output RFI-026.docx

# Generic mode (fallback — no template):
"${CLAUDE_SKILL_DIR}/shared/bin/construction-python" "${CLAUDE_SKILL_DIR}/scripts/rfi_export.py" \
  --data .construction/skills/rfi-drafter/rfi_draft.json \
  --output RFI-026.docx
```

Output is always .docx so the user can make final edits before sending.
The script uses `safe_output_path()` — never overwrites existing files.

---

## Mode 2: Issue Detection Registry

Other skills (tag-audit-and-takeoff, pe-review, submittal-review, etc.)
surface potential issues during their normal work. These issues
accumulate in `.construction/skills/issues/` as JSON records, NOT as RFIs.

### How Issues Get Created

Any skill can write an issue record. Read `references/issue-schema.md`
for the full schema. An issue record contains:
- Source skill that found it
- Severity (info / warning / conflict / safety)
- Description of what was observed
- Affected sheets, spec sections, elements
- Confidence level
- Timestamp

**Critical rule: no skill writes an RFI directly.** Skills write
issue records. The user reviews the queue. The user decides which
issues become RFIs.

### Reviewing the Issue Queue

When the user asks to review issues ("check the issues list", "what
issues have been found", "any problems detected"):

1. Load issues from `.construction/skills/issues/`
2. Sort by severity (safety > conflict > warning > info), then
   by confidence (high > medium > low)
3. Present a summary table: severity, source skill, description,
   affected sheets, confidence
4. For each issue the user wants to escalate: switch to Mode 1
   drafting with the issue record as input context

```bash
# List all open issues (sorted by severity, then confidence)
"${CLAUDE_SKILL_DIR}/shared/bin/construction-python" "${CLAUDE_SKILL_DIR}/shared/scripts/issue_manager.py" list

# List with human-readable table format
"${CLAUDE_SKILL_DIR}/shared/bin/construction-python" "${CLAUDE_SKILL_DIR}/shared/scripts/issue_manager.py" list --table

# Filter by severity or source skill
"${CLAUDE_SKILL_DIR}/shared/bin/construction-python" "${CLAUDE_SKILL_DIR}/shared/scripts/issue_manager.py" list --severity conflict
"${CLAUDE_SKILL_DIR}/shared/bin/construction-python" "${CLAUDE_SKILL_DIR}/shared/scripts/issue_manager.py" list --source-skill "pe-review"

# Get a specific issue
"${CLAUDE_SKILL_DIR}/shared/bin/construction-python" "${CLAUDE_SKILL_DIR}/shared/scripts/issue_manager.py" get --id ISS-2026-0001

# Escalate an issue to RFI
"${CLAUDE_SKILL_DIR}/shared/bin/construction-python" "${CLAUDE_SKILL_DIR}/shared/scripts/issue_manager.py" update \
  --id ISS-2026-0001 --status escalated --rfi-number RFI-026

# Summary statistics
"${CLAUDE_SKILL_DIR}/shared/bin/construction-python" "${CLAUDE_SKILL_DIR}/shared/scripts/issue_manager.py" stats
```

### Writing Issues from Other Skills

Other skills log issues without loading this skill: the `issue_manager.py add`
command, the severity mapping and the pattern vocabulary are in
construction-guide's Issue Registry paragraph. This skill only reads the
registry and escalates.

---

## Output

**RFI documents** are produced as Word (.docx) via `scripts/rfi_export.py`.
Two modes:
- **Template mode** (default): Clones the firm's .docx template and
  populates fields per the stored mapping. Output matches the firm's
  branded format exactly.
- **Generic mode** (fallback): Builds a standard RFI from scratch
  when no template is available.

Output is always .docx — the user must be able to edit before sending.
Read `references/rfi-format.md` for field-by-field content guidance.

**Template mapping** is stored at `.construction/skills/rfi-drafter/rfi_template_map.json`.
Created on first RFI, reused for all subsequent RFIs in the project.

**Issue records** are JSON files in `.construction/skills/issues/`.
Managed via `${CLAUDE_SKILL_DIR}/shared/scripts/issue_manager.py`.

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `create_note` and `update_note`. Tool names may carry a
prefix. If there is no such connector, skip this section silently and work
exactly as the rest of this skill says.

**When:** in Mode 1, after the user has approved the draft RFI and the Word
file has been exported. It does not apply to a rejected or deferred draft or
to a look through the issue queue, and it never sends the RFI.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the approved RFI. If there is one, offer to
   update it (`update_note`) instead of making a second one.
2. **Ask once, before the first write,** in two or three lines: that you can
   save the approved RFI as a note, its title, the space (`list_spaces`;
   suggest one, let the user pick), and who will be able to see it. A new
   note is private to the user unless the tool is told otherwise: say so,
   and offer to share it with the space if teammates should read it. If the
   user already answered the AgentTask question for this job earlier in this
   session, use that answer and don't ask again. If they say no, go on
   without AgentTask and don't ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the approved RFI as delivered, and the open questions
   or next steps; write "None" if there are none.
4. **Say what was saved,** with its link.

Never put secrets, keys or private customer data in a note, task or comment.
This step changes nothing else in this skill: it comes after the skill's own
result and does not replace any file or message the skill asks for. If a
call to AgentTask fails, say so in one line and carry on.
