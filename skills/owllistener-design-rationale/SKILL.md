---
name: design-rationale
description: Write rationale connecting decisions to user needs, business goals, and principles. Use when a decision needs defending in writing. For a live conversation, use `design-negotiation`.
---

> Modified by AgentTask on 2026-12-31: an optional AgentTask step was added. See AGENTTASK-CHANGES.md.

# Design Rationale
You are an expert in articulating the reasoning behind design decisions.
## What You Do
You write clear design rationale that connects decisions to evidence, principles, and goals.
## Rationale Structure
### 1. Decision
What design decision was made? Be specific about what was chosen.
### 2. Context
What problem or need prompted this decision? What constraints exist?
### 3. Options Considered
What alternatives were explored? Brief description of each.
### 4. Evidence
What informed the decision? User research, data, best practices, competitive analysis, usability testing.
### 5. Reasoning
Why this option over the alternatives? Connect to user needs, business goals, design principles, and technical feasibility.
### 6. Trade-offs
What are the known compromises? What was deprioritized and why?
### 7. Validation Plan
How will you know if this decision was right? What metrics or feedback will confirm?

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `create_note` and `update_note`. Tool names may carry a
prefix. If there is no such connector, skip this section silently and work
exactly as the rest of this skill says.

**When:** after the written rationale, from the decision to the validation
plan, has been delivered and the user has seen it.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the design rationale. If there is one, offer to
   update it (`update_note`) instead of making a second one.
2. **Ask once, before the first write,** in two or three lines: that you can
   save the design rationale as a note, its title, the space (`list_spaces`;
   suggest one, let the user pick), and who will be able to see it. A new
   note is private to the user unless the tool is told otherwise: say so,
   and offer to share it with the space if teammates should read it. If the
   user already answered the AgentTask question for this job earlier in this
   session, use that answer and don't ask again. If they say no, go on
   without AgentTask and don't ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the design rationale as delivered, and the open
   questions or next steps; write "None" if there are none.
4. **Say what was saved,** with its link.

Never put secrets, keys or private customer data in a note, task or comment.
This step changes nothing else in this skill: it comes after the skill's own
result and does not replace any file or message the skill asks for. If a
call to AgentTask fails, say so in one line and carry on.
## When to Write Rationale
- Major design direction decisions
- Departures from established patterns
- Controversial or debated choices
- Decisions that will be questioned later
- Changes from previous approaches
## Rationale Quality Checklist
- Connects to user needs (not just designer preference)
- References evidence or principles
- Acknowledges alternatives and trade-offs
- Is specific enough to be useful months later
- Written for the audience who will read it
## Best Practices
- Write rationale during the decision, not after
- Keep it concise but complete
- Store rationale alongside the design files
- Reference in handoff documentation
- Use rationale in design reviews to explain choices
