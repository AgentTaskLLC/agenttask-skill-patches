# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/obra/superpowers
- Source: https://github.com/obra/superpowers/tree/522986dabe61efd8bee711a6ffe30df679cf6195/skills/brainstorming
- Licence: MIT (full text in LICENSE-UPSTREAM)
- Date: 2026-12-31

The author does not endorse AgentTask or this copy. The original skill is listed separately as `superpowers-brainstorming`.

## What changed

Only `SKILL.md` was changed:

- Front matter `name`: `brainstorming` became `brainstorming-agenttask`, so both versions can be installed side by side.
- Front matter `description`: the original text is kept; this was added at the end: "This AgentTask version can also save the agreed design to AgentTask as a note, if you agree."
- A one-line notice that AgentTask modified the file was added below the front matter.
- One section, "AgentTask (optional)", was added after "The Written Design" and before "Red Flags". With an AgentTask connector in the session, after the design doc is approved, it offers to save the design as a note (title, agreed design, open questions) and to link it to an existing task, after one question to the user. Without a connector the section is skipped.

`LICENSE-UPSTREAM` and this file were added. Every other file is an unchanged copy.

## What was removed

Nothing was removed. The only rewording is the handover pointers, listed at the end of this file.

## Needs

This skill points to other skills of the same repository. Except for the handover pointers listed at the end of this file, the pointers are as the author wrote them and lead to the author's originals. Those skills are separate and not included here:

- `superpowers:writing-plans`

## Handover pointers changed

`superpowers:writing-plans` now reads `writing-plans-agenttask`, so the handover goes to AgentTask's copy of the planning skill. This is the only edit to the author's own sentences (2 places). If AgentTask's copy of the next skill is not installed, use the author's original instead.

## Second round (31 Dec 2026)

After a live trial, the "AgentTask (optional)" section was reworded. Nothing outside that section changed.

- The question is now asked once for the whole job: the note, the task and subtasks made by the planning skill, the progress updates made by the executing skill, and whether the task may be closed at the end. A no holds for the skills that follow.
- The note gets one line, "AgentTask choices", that records the answer for a later session.
- Third round: the question has a short form for small jobs, and it now says who can see the note (private unless shared).
