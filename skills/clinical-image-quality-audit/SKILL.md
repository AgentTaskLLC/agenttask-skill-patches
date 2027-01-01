---
name: image-quality-audit
description: Assesses medical image quality against clinical standards and identifies optimization opportunities. Use when user mentions "image quality audit", "artifact review", "dose analysis", "protocol deviation", "quality metrics", "diagnostic adequacy", or "technique optimization".
---

> Modified by AgentTask on 2026-12-31: an optional AgentTask step was added. See AGENTTASK-CHANGES.md.

# Image Quality Audit Skill

## Triggers

- "image quality audit"
- "artifact review"
- "dose analysis"
- "protocol deviation"
- "quality metrics"
- "diagnostic adequacy"
- "technique optimization"

## Parameters

- `audit_type` (required): Type of quality assessment
  - `artifact` - Motion, noise, streak artifacts
  - `dose` - Radiation dose optimization and DRL compliance
  - `protocol` - Protocol adherence and deviation analysis
  - `adequacy` - Diagnostic sufficiency for intended purpose
  - `technique` - Technical parameters review
  - `comprehensive` - Full quality review
- `modality` (required): Imaging modality to audit
- `time_range` (optional): Audit period - defaults to last 7 days
- `sample_size` (optional): Studies to review - defaults to all in range
- `severity_threshold` (optional): Minimum severity to flag

## Evaluation Criteria

- **Artifacts**: Type, severity (1-5), impact on diagnostic utility
- **Dose**: DLP, CTDIvol vs. ACR reference levels, size-adjusted metrics
- **Protocol**: Coverage completeness, sequence selection, contrast timing
- **Adequacy**: Signal-to-noise, spatial resolution, positioning

## Output Format

Returns structured JSON with:
- Quality metrics summary
- Severity distribution
- Contributing factors analysis
- Improvement recommendations ranked by impact
- Training priorities for technologist/site issues

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `list_task_groups`, `create_note`, `create_task`,
`create_subtask` and `link_entities`. Tool names may carry a prefix. If
there is no such connector, skip this section silently and work exactly as
the rest of this skill says.

**When:** after the structured JSON result of the audit has been delivered
and the user has seen it. The step is not part of that JSON. Save it as a
readable summary, and leave out study and patient identifiers and the names
of technologists.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the image quality audit and for a task about
   the same work. If either exists, show it and offer to update or reuse it.
2. **Ask once, for both, before the first write,** in two or three lines:
   that you can save the image quality audit as a note and create one task
   with one subtask for each of the improvement recommendations, linked to
   the note; the space and group (`list_spaces`, `list_task_groups`; suggest
   one, let the user pick); and who will be able to see the note. A new note
   is private to the user unless the tool is told otherwise: say so. The
   user may take one part and drop the other. If they already answered the
   AgentTask question for this job earlier in this session, use that answer
   and don't ask again. If they say no, go on without AgentTask and don't
   ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the image quality audit as delivered, and the open
   questions or next steps; write "None" if there are none.
4. **Create the task** (`create_task`, then `create_subtask` for each of the
   improvement recommendations, in the order and with the titles used in the
   image quality audit), with one sentence on the goal in its description,
   and link the note to it (`link_entities`). When reusing a task, add only
   the subtasks it lacks. If the note is private and the task is not, say
   so: teammates who open the task cannot read the note.
5. **Leave everything open.** Don't assign, start or close anything.
6. **Say what was saved, created and linked,** with codes or links.

Never put secrets, keys or private customer data in a note, task or comment.
This skill's results can hold personal, legal or financial details. Keep the
note private, leave names and identifying details out of task and subtask
titles, and say so in your question. This step changes nothing else in this
skill: it comes after the skill's own result and does not replace any file
or message the skill asks for. If a call to AgentTask fails, say so in one
line and carry on.

## Usage Examples

```
audit_type: artifact
modality: CT
time_range: last_week
severity_threshold: 3

audit_type: dose
modality: CT
time_range: last_month
```

## Standards Reference

- ACR Physical Parameters for CT, MRI, Ultrasound, Mammography
- ICRP and ACR dose reference levels
- modality-specific practice guidelines
