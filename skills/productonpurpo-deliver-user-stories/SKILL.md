---
name: deliver-user-stories
description: Generates user stories in the standard persona, action, benefit story format from product requirements or feature descriptions. Use when breaking a feature into stories for sprint planning, writing tickets, or communicating scope to engineering. For testable Given/When/Then acceptance criteria on a story, use deliver-acceptance-criteria; for boundary and failure scenarios, use deliver-edge-cases.
license: Apache-2.0
metadata:
  phase: deliver
  version: "2.1.0"
  updated: 2026-06-10
  category: specification
  frameworks: [triple-diamond, lean-startup, design-thinking]
  author: product-on-purpose
---

> Modified by AgentTask on 2026-12-31: an optional AgentTask step was added. See AGENTTASK-CHANGES.md.

<!-- PM-Skills | https://github.com/product-on-purpose/pm-skills | Apache 2.0 -->
# User Stories

User stories are concise descriptions of functionality from the user's perspective. They capture who needs something, what they need, and why - without prescribing how to build it. Good user stories enable teams to break large features into estimable, deliverable increments while maintaining focus on user value.

## When to Use

- After PRD approval, when breaking down features for implementation
- During sprint planning to create actionable work items
- When writing tickets for engineering teams
- When communicating requirements to stakeholders in accessible terms
- When prioritizing a backlog based on user value

## When NOT to Use

- You need deeper, QA-ready Given/When/Then coverage for a single story or slice -> use `deliver-acceptance-criteria`
- You need the feature-wide catalog of boundary conditions and failure scenarios -> use `deliver-edge-cases`
- The feature itself is not yet specified -> use `deliver-prd` first; stories should trace back to documented requirements
- You want refinement-session outcomes (estimates, scope decisions, open questions) -> use `iterate-refinement-notes`

## Instructions

When asked to create user stories, follow these steps:

1. **Understand the Feature Context**
   Review the PRD or feature description. Understand the overall goal, target users, and scope boundaries. User stories should trace back to documented requirements.

2. **Identify User Personas**
   Determine which users interact with this feature. Each story should be written for a specific persona, not generic "users." Different personas may need different stories for the same feature.

3. **Break Down by User Goal**
   Decompose the feature into distinct user goals. Each story should deliver a complete, valuable capability - something the user can actually do when the story is done.

4. **Write Story Statements**
   Use the format: "As a [persona], I want [action] so that [benefit]." The benefit clause is critical - it explains why this matters and helps prioritize.

5. **Define Acceptance Criteria**
   Write specific, testable criteria using Given/When/Then format. Acceptance criteria define "done" - if all criteria pass, the story is complete.

6. **Apply INVEST Criteria**
   Validate each story against INVEST: Independent, Negotiable, Valuable, Estimable, Small, Testable. Revise stories that don't meet these criteria.

7. **Add Context and Notes**
   Include relevant design references, technical considerations, and dependencies. These help implementers understand the full picture.

## Output Format

Use the template in `references/TEMPLATE.md` to structure the output. A complete output carries, per story: Story Header; User Story Statement; Context & Background; Acceptance Criteria; Design Notes; Technical Notes; Dependencies; Out of Scope; and Open Questions where any remain. Multi-story documents nest these sections under one heading per story, as the example shows.

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `list_task_groups`, `create_note`, `create_task`,
`create_subtask` and `link_entities`. Tool names may carry a prefix. If
there is no such connector, skip this section silently and work exactly as
the rest of this skill says.

**When:** once the quality checklist below is met and the user has seen the
complete set of stories with their acceptance criteria.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the user story document and for a task about
   the same work. If either exists, show it and offer to update or reuse it.
2. **Ask once, for both, before the first write,** in two or three lines:
   that you can save the user story document as a note and create one task
   with one subtask for each of the user stories, linked to the note; the
   space and group (`list_spaces`, `list_task_groups`; suggest one, let the
   user pick); and who will be able to see the note. A new note is private
   to the user unless the tool is told otherwise: say so, and offer to share
   it with the space if teammates should read it. The user may take one part
   and drop the other. If they already answered the AgentTask question for
   this job earlier in this session, use that answer and don't ask again. If
   they say no, go on without AgentTask and don't ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the user story document as delivered, and the open
   questions or next steps; write "None" if there are none.
4. **Create the task** (`create_task`, then `create_subtask` for each of the
   user stories, in the order and with the titles used in the user story
   document), with one sentence on the goal in its description, and link the
   note to it (`link_entities`). When reusing a task, add only the subtasks
   it lacks. If the note is private and the task is not, say so: teammates
   who open the task cannot read the note.
5. **Leave everything open.** Don't assign, start or close anything.
6. **Say what was saved, created and linked,** with codes or links.

Never put secrets, keys or private customer data in a note, task or comment.
This step changes nothing else in this skill: it comes after the skill's own
result and does not replace any file or message the skill asks for. If a
call to AgentTask fails, say so in one line and carry on.

## Quality Checklist

Before finalizing, verify:

- [ ] Each story follows "As a... I want... so that..." format
- [ ] Stories are independent (can be built in any order)
- [ ] Acceptance criteria use Given/When/Then format
- [ ] Each criterion is testable (someone can verify pass/fail)
- [ ] Stories are small enough to complete in one sprint
- [ ] No implementation details in the story statement
- [ ] Benefit clause explains why this matters to the user

## Examples

See `references/EXAMPLE.md` for a completed example.
