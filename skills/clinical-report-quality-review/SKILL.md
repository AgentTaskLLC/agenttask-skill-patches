---
name: report-quality-review
description: Monitors and improves radiology report quality through systematic audit and feedback. Use when user mentions "report quality review", "discrepancy audit", "report completeness", "addendum analysis", or needs quality assurance.
---

> Modified by AgentTask on 2026-12-31: an optional AgentTask step was added. See AGENTTASK-CHANGES.md.

# Report Quality Review Skill

## Triggers

- "report quality review"
- "discrepancy audit"
- "report completeness"
- "addendum analysis"
- "quality improvement"
- "peer review"
- "report turnaround"

## Parameters

- `review_type` (required): Type of quality review
  - `completeness` - Required element adherence
  - `discrepancy` - Error and miss analysis
  - `turnaround` - TAT compliance monitoring
  - `communication` - Critical result documentation
  - `attribution` - Report signature verification
  - `cqi` - Continuous quality improvement tracking
- `modality` (optional): Filter by imaging type
- `time_range` (optional): Review period - defaults to last 30 days
- `urgency` (optional): Filter by clinical setting (ED, inpatient, outpatient)

## Quality Metrics Tracked

- **Completeness**: Required elements, comparison documentation, impression presence
- **Accuracy**: Discrepancy rates, addendum rates, amended findings
- **Timeliness**: TAT by setting, protocol compliance, pending report alerts
- **Communication**: Critical result documentation, escalation compliance
- **Format**: Structured data presence,标准化 terminology use

## Output Format

Returns structured JSON with:
- Quality score by metric category
- Trend analysis (improving/declining)
- Individual radiologist feedback (anonymized aggregates)
- Improvement recommendations
- Peer review learning points

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `list_task_groups`, `create_note`, `create_task`,
`create_subtask` and `link_entities`. Tool names may carry a prefix. If
there is no such connector, skip this section silently and work exactly as
the rest of this skill says.

**When:** after the structured JSON result of the review has been delivered
and the user has seen it. The step is not part of that JSON. Save it as a
readable summary with aggregate figures only, and leave out patient
identifiers and the names of radiologists.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the report quality review and for a task about
   the same work. If either exists, show it and offer to update or reuse it.
2. **Ask once, for both, before the first write,** in two or three lines:
   that you can save the report quality review as a note and create one task
   with one subtask for each of the improvement recommendations, linked to
   the note; the space and group (`list_spaces`, `list_task_groups`; suggest
   one, let the user pick); and who will be able to see the note. A new note
   is private to the user unless the tool is told otherwise: say so. The
   user may take one part and drop the other. If they already answered the
   AgentTask question for this job earlier in this session, use that answer
   and don't ask again. If they say no, go on without AgentTask and don't
   ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the report quality review as delivered, and the open
   questions or next steps; write "None" if there are none.
4. **Create the task** (`create_task`, then `create_subtask` for each of the
   improvement recommendations, in the order and with the titles used in the
   report quality review), with one sentence on the goal in its description,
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
review_type: completeness
modality: CT
time_range: last_month

review_type: discrepancy
time_range: last_quarter
urgency: ED
```

## Integration Points

- RIS for report content and timestamps
- PACS for comparison study tracking
- Communication logs for critical result verification
- Peer review system for discrepancy classification
