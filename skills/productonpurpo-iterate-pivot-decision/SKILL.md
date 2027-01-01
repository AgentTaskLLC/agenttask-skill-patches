---
name: iterate-pivot-decision
description: Documents a strategic pivot or persevere decision with the evidence, analysis, and rationale. Use when evaluating whether to change direction on a product, feature, or strategy based on market feedback.
license: Apache-2.0
metadata:
  phase: iterate
  version: "2.1.1"
  updated: 2026-06-22
  category: reflection
  frameworks: [triple-diamond, lean-startup, design-thinking]
  author: product-on-purpose
---

> Modified by AgentTask on 2026-12-31: an optional AgentTask step was added. See AGENTTASK-CHANGES.md.

<!-- PM-Skills | https://github.com/product-on-purpose/pm-skills | Apache 2.0 -->
# Pivot Decision

A pivot decision document captures the analysis and rationale behind a strategic direction change.or the decision to stay the course. Based on the Lean Startup concept of "pivot or persevere," this artifact ensures major strategic decisions are made with evidence, communicated clearly, and preserved for organizational learning.

## When to Use

- After significant validated learning suggests the current direction may not work
- At planned pivot-or-persevere checkpoints (e.g., after MVP launch)
- When key hypotheses have been invalidated by market feedback
- During strategy reviews when considering major direction changes
- When stakeholders are debating whether to change course

## When NOT to Use

- You are reporting experiment results without a direction decision attached -> use `measure-experiment-results`
- The decision is technical or architectural rather than directional -> use `develop-adr`
- You want to explore candidate directions before deciding anything -> use `define-opportunity-tree`
- The team needs the period-end reflection ceremony -> use `iterate-retrospective`; a pivot call is a decision document, not a retro
- The product is not built yet, and the question is whether to build a new idea, feature, or scope change at all (a build / validate / cut verdict) -> use `foundation-build-risk-review`; a pivot call weighs market feedback on something already shipped

## Instructions

When asked to document a pivot decision, follow these steps:

1. **Summarize Current State**
   Document what you're currently doing, how long you've been doing it, what you've invested, and what results you've achieved. This grounds the decision in reality.

2. **Present the Evidence**
   Compile all relevant data: metrics, user feedback, experiment results, market signals. Be comprehensive.include evidence that supports both staying and changing course.

3. **Review Hypotheses**
   Revisit the original hypotheses that justified the current direction. Which have been validated? Which have been invalidated? Which remain untested?

4. **Define Options**
   Articulate at least three options: persevere (continue current direction), and two or more distinct pivot options. Describe each option concretely.what would change?

5. **Analyze Each Option**
   Evaluate options against key criteria: market opportunity, competitive advantage, team capability, resource requirements, and risk. Use evidence, not opinions.

6. **Make the Decision**
   State the chosen direction clearly. Explain the rationale, acknowledging trade-offs. If the team disagrees, capture dissenting views.

7. **Plan Implementation**
   Outline what happens next: immediate actions, resource needs, success criteria for the new direction, and communication plan.

## Output Format

Use the template in `references/TEMPLATE.md` to structure the output. A complete decision document fills every template section: Overview; Executive Summary; Current State; Evidence Summary; Hypothesis Review; Options Considered; Analysis; Decision; Implementation Plan; Communication Plan; and Appendix.

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `list_task_groups`, `create_note`, `create_task`,
`create_subtask` and `link_entities`. Tool names may carry a prefix. If
there is no such connector, skip this section silently and work exactly as
the rest of this skill says.

**When:** after step 7 (Plan Implementation), once the complete decision
document has been delivered and the user agrees that it states the decision
correctly. If the Implementation Plan lists no immediate actions, offer only
the note.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the pivot decision document and for a task
   about the same work. If either exists, show it and offer to update or
   reuse it.
2. **Ask once, for both, before the first write,** in two or three lines:
   that you can save the pivot decision document as a note and create one
   task with one subtask for each of the immediate actions in the
   Implementation Plan, linked to the note; the space and group
   (`list_spaces`, `list_task_groups`; suggest one, let the user pick); and
   who will be able to see the note. A new note is private to the user
   unless the tool is told otherwise: say so, and offer to share it with the
   space if teammates should read it. The user may take one part and drop
   the other. If they already answered the AgentTask question for this job
   earlier in this session, use that answer and don't ask again. If they say
   no, go on without AgentTask and don't ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the pivot decision document as delivered, and the open
   questions or next steps; write "None" if there are none.
4. **Create the task** (`create_task`, then `create_subtask` for each of the
   immediate actions in the Implementation Plan, in the order and with the
   titles used in the pivot decision document), with one sentence on the
   goal in its description, and link the note to it (`link_entities`). When
   reusing a task, add only the subtasks it lacks. If the note is private
   and the task is not, say so: teammates who open the task cannot read the
   note.
5. **Leave everything open.** Don't assign, start or close anything.
6. **Say what was saved, created and linked,** with codes or links.

Never put secrets, keys or private customer data in a note, task or comment.
This step changes nothing else in this skill: it comes after the skill's own
result and does not replace any file or message the skill asks for. If a
call to AgentTask fails, say so in one line and carry on.

## Quality Checklist

Before finalizing, verify:

- [ ] Current state includes honest assessment of results
- [ ] Evidence is comprehensive, not cherry-picked
- [ ] Multiple options are analyzed fairly
- [ ] Decision rationale is clear and evidence-based
- [ ] Implementation plan is actionable
- [ ] Dissenting views are captured

## Examples

See `references/EXAMPLE.md` for a completed example.
