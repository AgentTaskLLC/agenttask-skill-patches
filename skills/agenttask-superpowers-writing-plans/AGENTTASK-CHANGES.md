# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/obra/superpowers
- Source: https://github.com/obra/superpowers/tree/522986dabe61efd8bee711a6ffe30df679cf6195/skills/writing-plans
- Licence: MIT (full text in LICENSE-UPSTREAM)
- Date: 2026-12-31

The author does not endorse AgentTask or this copy. The original skill is listed separately as `superpowers-writing-plans`.

## What changed

Only `SKILL.md` was changed:

- Front matter `name`: `writing-plans` became `writing-plans-agenttask`, so both versions can be installed side by side.
- Front matter `description`: the original text is kept; a full stop and this was added at the end: "This AgentTask version can also save the accepted plan to AgentTask as tasks, if you agree."
- A one-line notice that AgentTask modified the file was added below the front matter.
- One section, "AgentTask (optional)", was added at the end of the file, after "Execution Handoff". With an AgentTask connector in the session, after the plan is accepted, it offers to create one task for the plan with one subtask per plan task (or one task per plan task if the plan is large), after a search for an existing task and one question to the user. Without a connector the section is skipped.

`LICENSE-UPSTREAM` and this file were added. Every other file is an unchanged copy.

## What was removed

Nothing was removed. The only rewording is the handover pointers, listed at the end of this file.

## Needs

This skill points to other skills of the same repository. Except for the handover pointers listed at the end of this file, the pointers are as the author wrote them and lead to the author's originals. Those skills are separate and not included here:

- `superpowers:using-git-worktrees`
- `superpowers:subagent-driven-development`
- `superpowers:executing-plans`

## Handover pointers changed

`superpowers:executing-plans` now reads `executing-plans-agenttask`, so the handover goes to AgentTask's copy of the executing skill. The pointer to `superpowers:subagent-driven-development` is unchanged. Together with the announce line (see the third round below), these are the only edits to the author's own sentences (3 places). If AgentTask's copy of the next skill is not installed, use the author's original instead.

## Second round (31 Dec 2026)

After a live trial, the "AgentTask (optional)" section was reworded. Nothing outside that section changed.

- If the user already answered the AgentTask question for this job, the skill does not ask again; it says in one line what it is about to create. A choice read from a note in another session is confirmed in one line first.
- The design note, if one is found, is linked to the task.
- The task description gets one line, "AgentTask choices", for the executing skill.
- Third round: the announce line uses this copy's own name (`writing-plans-agenttask`; one more edit to the author's sentences), the question has a short form for small plans, and the summary warns when a private note is linked to a shared task.
