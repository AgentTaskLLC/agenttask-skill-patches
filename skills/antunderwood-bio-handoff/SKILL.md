---
name: bio-handoff
description: Compact the current session into a handoff note so a fresh agent session or a colleague can continue. Use when the context is filling up or work pauses.
disable-model-invocation: true
---

> Modified by AgentTask on 2026-12-31: an optional AgentTask step was added. See AGENTTASK-CHANGES.md.

# bio-handoff

**You type this:** `/bio-handoff`. The agent never starts it by itself.

Write `docs/handoff/YYYY-MM-DD-<slug>.md` (or a comment on the relevant tracker issue if the user prefers) with:

1. **Goal** in one sentence and links to spec, tickets, decision records.
2. **State:** what is done (commits, PRs), what is in progress (branch, failing test name), what is next.
3. **Decisions made this session** and whether they are in decision records yet.
4. **Facts discovered** about data or tools (versions, conventions, quirks), already respecting `bio-data-policy`.
5. **Traps:** things that looked right but were not; commands that are slow; flaky tests.
6. **Exact command** to run the fast end-to-end check and see the current state.

Keep it under 60 lines. Write for a reader with no access to this conversation. Do not include data records or identifiers.
- Write for a bioinformatician, not a software engineer: plain words, no jargon such as "oracle" or "fixture" (word list in `bio-tdd`).

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `create_note` and `update_note`. Tool names may carry a
prefix. If there is no such connector, skip this section silently and work
exactly as the rest of this skill says.

**When:** after the handoff file has been written, or the tracker comment
the user preferred has been posted. If the user is still choosing where the
handoff goes, name AgentTask in that same question. Leave out data records
and identifiers, as the skill requires.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the handoff summary. If there is one, offer to
   update it (`update_note`) instead of making a second one.
2. **Ask once, before the first write,** in two or three lines: that you can
   save the handoff summary as a note, its title, the space (`list_spaces`;
   suggest one, let the user pick), and who will be able to see it. A new
   note is private to the user unless the tool is told otherwise: say so,
   and offer to share it with the space if teammates should read it. If the
   user already answered the AgentTask question for this job earlier in this
   session, use that answer and don't ask again. If they say no, go on
   without AgentTask and don't ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the handoff summary as delivered, and the open
   questions or next steps; write "None" if there are none.
4. **Say what was saved,** with its link.

Never put secrets, keys or private customer data in a note, task or comment.
This step changes nothing else in this skill: it comes after the skill's own
result and does not replace any file or message the skill asks for. If a
call to AgentTask fails, say so in one line and carry on.
