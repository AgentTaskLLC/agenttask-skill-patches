---
name: review-response
description: Systematic review response workflow from comment analysis to professional rebuttal writing. Use when the user asks to "write rebuttal", "respond to reviewers", "draft review response", or "analyze review comments". Improves paper acceptance rates.
tags: [Research, Academic, Rebuttal, Paper Writing]
version: 0.1.0
---

> Modified by AgentTask on 2026-12-31: an optional AgentTask step was added. See AGENTTASK-CHANGES.md.

# Review Response

A systematic review response workflow that helps researchers efficiently and professionally reply to reviewer comments.

## Core Features

1. **Review Analysis** - Parse and classify reviewer comments (Major/Minor/Typo/Misunderstanding)
2. **Response Strategy** - Develop response strategies for different comment types (Accept/Defend/Clarify/Experiment)
3. **Rebuttal Writing** - Write structured, professional rebuttal documents
4. **Tone Management** - Optimize tone to maintain professionalism, respect, and evidence-based arguments

## Workflow

```
Receive reviewer comments -> Parse and classify -> Develop strategy -> Write responses -> Tone check -> Final rebuttal
```

## When to Use

Use this skill when you need to:
- "Help me write a rebuttal"
- "How to respond to reviewer comments"
- "Analyze these review comments"
- "Develop a review response strategy"

## Usage Steps

1. **Provide reviewer comments** - Share the reviewer comments text or file with Claude
2. **Analysis and classification** - Claude automatically parses and classifies the comments
3. **Strategy recommendations** - Receive response strategy suggestions for each comment
4. **Write rebuttal** - Generate a structured rebuttal document based on the strategy
5. **Optimize tone** - Review and optimize the professionalism and politeness of responses

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `list_task_groups`, `create_note`, `create_task`,
`create_subtask` and `link_entities`. Tool names may carry a prefix. If
there is no such connector, skip this section silently and work exactly as
the rest of this skill says.

**When:** after step 5, once the rebuttal has been delivered with its tone
check done and the user has seen it. The items are the response rows marked
as a planned experiment or `unresolved`; if there are none, offer the note
only. Nothing is sent to the journal or the reviewers.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the rebuttal and for a task about the same
   work. If either exists, show it and offer to update or reuse it.
2. **Ask once, for both, before the first write,** in two or three lines:
   that you can save the rebuttal as a note and create one task with one
   subtask for each of the planned experiments and unresolved points, linked
   to the note; the space and group (`list_spaces`, `list_task_groups`;
   suggest one, let the user pick); and who will be able to see the note. A
   new note is private to the user unless the tool is told otherwise: say
   so, and offer to share it with the space if teammates should read it. The
   user may take one part and drop the other. If they already answered the
   AgentTask question for this job earlier in this session, use that answer
   and don't ask again. If they say no, go on without AgentTask and don't
   ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the rebuttal as delivered, and the open questions or
   next steps; write "None" if there are none.
4. **Create the task** (`create_task`, then `create_subtask` for each of the
   planned experiments and unresolved points, in the order and with the
   titles used in the rebuttal), with one sentence on the goal in its
   description, and link the note to it (`link_entities`). When reusing a
   task, add only the subtasks it lacks. If the note is private and the task
   is not, say so: teammates who open the task cannot read the note.
5. **Leave everything open.** Don't assign, start or close anything.
6. **Say what was saved, created and linked,** with codes or links.

Never put secrets, keys or private customer data in a note, task or comment.
This step changes nothing else in this skill: it comes after the skill's own
result and does not replace any file or message the skill asks for. If a
call to AgentTask fails, say so in one line and carry on.

## Core Principles

- **Professionalism** - Maintain an academically professional tone and expression
- **Respectfulness** - Respect the reviewers' opinions and time
- **Evidence-based** - Support every response with sufficient reasoning and evidence
- **Completeness** - Ensure all reviewer comments receive a response

## Success Factors (Based on ICLR Spotlight Paper Analysis)

Key lessons extracted from successful rebuttal cases:

### 1. Acknowledge Strengths, Respond Positively to Criticism
- Reviewers will first acknowledge the paper's strengths (novelty, impact, practical applicability)
- Even spotlight papers receive constructive criticism
- **Strategy**: Thank reviewers for acknowledged strengths first, then address criticism specifically

### 2. Provide Clarity and Intuitive Understanding
- Even high-quality papers may have clarity issues
- Need to provide intuition and detailed explanations for readers with different backgrounds
- **Strategy**: Expand key sections, move technical details to appendix, add step-by-step walkthroughs

### 3. Thorough Justification of Experimental Setup
- Need to justify experimental setup choices
- Consider and discuss alternative metrics
- Provide comprehensive experiments to support claims
- **Strategy**: Add ablation studies, explain why specific experimental setups were chosen

### 4. Emphasis on Ethical Considerations
- For research involving privacy, security, and other sensitive topics, ethical considerations are crucial
- Reviewers pay special attention to ethical implications
- **Strategy**: Proactively discuss ethical considerations, even if reviewers don't explicitly request it

### 5. Highlight Practical Application Value
- Reviewers value practical applicability and scalability of methods
- "Easily applicable" and "scalable" are important strengths
- **Strategy**: Emphasize practical benefits and scalability in the rebuttal

## Integration with active installed writing memory

When the rebuttal task involves:
- tone calibration,
- rebuttal phrasing,
- clarification language,
- structuring multi-point responses,
- or learning from strong prior paper/review writing,

read the active installed writing memory before drafting:

- `~/.claude/skills/ml-paper-writing/references/knowledge/paper-miner-writing-memory.md` on Claude Code installs
- the equivalent installed skill-home path on Codex/OpenCode branches
- otherwise skip this optional memory and continue with the local review-response references

### Default read order for rebuttal work

1. reviewer comments and paper context
2. optional `paper-miner-writing-memory.md` if available
3. `references/response-strategies.md`
4. `references/rebuttal-templates.md`
5. `references/tone-guidelines.md`

Read narrowly:
- start with `How this helps our writing`,
- then inspect `Reusable phrasing`,
- then inspect `Venue-specific signals` if the rebuttal is venue-sensitive,
- use `Writing patterns mined` only when the response needs stronger rhetorical structure.

Do not quote the memory mechanically. Use it to improve structure, clarity, restraint, and professionalism.

## Evidence anchor rule

Every response row must include one of:
- paper location,
- result table / figure / analysis artifact,
- citation / Evidence Record ID,
- planned experiment with status,
- `unresolved` if no evidence exists yet.

Do not claim "we added experiments" or "the results show" without naming the artifact. If an objection has multiple atomic points, split it and cover each point separately.

## Reference Documents

For detailed guides, refer to:
- `references/review-classification.md` - Review comment classification criteria
- `references/response-strategies.md` - Response strategy library
- `references/rebuttal-templates.md` - Rebuttal templates and examples
- `references/tone-guidelines.md` - Tone and expression guidelines

## Related Tools

- **Agent**: `rebuttal-writer` - Dedicated agent for rebuttal writing and optimization
- **Command**: `/rebuttal <review_file>` - Quick-start the rebuttal workflow
