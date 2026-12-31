# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/obra/superpowers
- Source: https://github.com/obra/superpowers/tree/522986dabe61efd8bee711a6ffe30df679cf6195/skills/executing-plans
- Licence: MIT (full text in LICENSE-UPSTREAM)
- Date: 2026-12-31

The author does not endorse AgentTask or this copy. The original skill is listed separately as `superpowers-executing-plans`.

## What changed

Only `SKILL.md` was changed:

- Front matter `name`: `executing-plans` became `executing-plans-agenttask`, so both versions can be installed side by side.
- Front matter `description`: the original text is kept; a full stop and this was added at the end: "This AgentTask version can also save progress to AgentTask, if you agree."
- A one-line notice that AgentTask modified the file was added below the front matter.
- One section, "AgentTask (optional)", was added after "Setup" and before "The Task Loop". With an AgentTask connector in the session, if the plan was already saved to AgentTask, it marks the task in progress at the start, and marks a subtask done and adds a short comment after each finished and checked plan task, after one question to the user; it never marks a whole task done without the user saying so. Without a connector the section is skipped.

`LICENSE-UPSTREAM` and this file were added. Every other file is an unchanged copy.

## What was removed

Nothing was removed. The only rewording is the handover pointers, listed at the end of this file.

## Needs

This skill points to other skills of the same repository. Except for the handover pointers listed at the end of this file, the pointers are as the author wrote them and lead to the author's originals. Those skills are separate and not included here:

- `superpowers:subagent-driven-development` (its scripts `sdd-workspace`, `sdd-repo`, `task-brief` and `review-package` are called by path as a sibling folder, `../subagent-driven-development/`; without it `scripts/task-start` and `scripts/task-done` do not work)
- `superpowers:requesting-code-review` (its file `../requesting-code-review/code-reviewer.md`)
- `../using-superpowers/references/`
- `superpowers:writing-plans`
- `superpowers:using-git-worktrees`
- `superpowers:test-driven-development`
- `superpowers:systematic-debugging`
- `superpowers:verification-before-completion`
- `superpowers:finishing-a-development-branch`

## Handover pointers changed

The sentence that names the planning skill now also names `writing-plans-agenttask`. This is the only edit to the author's own sentences (1 place). If AgentTask's copy of the next skill is not installed, use the author's original instead.

## Second round (31 Dec 2026)

After a live trial, the "AgentTask (optional)" section was reworded. Nothing outside that section changed.

- If the user already answered the AgentTask question for this job, the skill does not ask again.
- Each progress comment now lists the changes made to the plan in that task, or says there were none.
- At the finish the skill adds a closing comment and updates the status line of a linked design note. It closes the task only if the user said so, at the start or now.
- Third round: an earlier no is checked before any search; the closing step now comes after the branch choice is carried out; "when everything passes" is defined; the note update keeps the rest of the note unchanged.
