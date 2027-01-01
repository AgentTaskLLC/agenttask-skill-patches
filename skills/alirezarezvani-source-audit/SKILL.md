---
name: source-audit
description: "Use before publishing a draft that cites links: verify that each claim is actually supported by the source it points to, link by link. Triggers include 审稿、核查信源、发布前检查、fact-check、这篇能不能发、里面说的对不对, or any review of an article, tool roundup, comparison, or review post with citations. Produces per-claim verdicts (supported, partial, contradicted, not found, unreachable) with quoted evidence. Not for copy-editing, structure review, or research from scratch."
license: MIT
metadata:
  version: 1.0.0
  author: zhengqiuyang
  category: marketing
  updated: 2026-11-18
---

> Modified by AgentTask on 2026-12-31: an optional AgentTask step was added. See AGENTTASK-CHANGES.md.

# Source Audit

Audit a finished draft before it is published: for every cited link, does the source actually support the claim the draft makes next to it?

Do only this. Typos, style, structure and tone belong to other skills; mixing them in hides the one failure that matters, **a claim the source never made**.

## Before Starting

Ask only what the draft cannot answer: the **draft path**, the **publish target** (blog, newsletter, docs, social long-form; it sets how strict to be) and the **scope** (full audit, or only links the author flags). If a link cannot be opened from this environment, say so up front and plan to mark it `unreachable`.

## Modes

- **Full audit** (default): extract, fetch, compare, write the report.
- **Risk-first**: only links that carry checkable facts (versions, prices, licenses, platform support, feature lists); list what was skipped.
- **Single link**: one verdict and its quote, no report.

## Workflow

1. **Extract links and context.**
   ```bash
   python3 scripts/extract_claims.py draft.md --json -o claims.json
   ```
   Each item has `url`, `link_text` and the paragraph `context`. If `link_count` is 0 but links are visible, run `--sample` to confirm the extractor works. List the checkable claims per context; mark subjective ones `opinion`. Read one paragraph up when context is thin, but never attribute the whole article to one link.
2. **Fetch every source.** Never decide from a search snippet or memory; projects change. Fetch rules per source type are in [references/verdict-examples.md](references/verdict-examples.md#fetching-sources). Never issue a verdict on an unreachable source.
3. **Compare claim by claim.** Every verdict needs a quoted passage that locates the evidence.

   | Verdict | Meaning |
   |---|---|
   | `supported` | The source explicitly backs every key part of the claim. |
   | `partial` | The source backs part of it, or the wording is too vague to confirm. |
   | `contradicted` | The source explicitly says something incompatible. |
   | `not-found` | The fact is absent from the source. Absence is not denial. |
   | `unreachable` | Fetch failed after a retry. |
   | `opinion` | Subjective; not audited. |

   Borderline cases (several links, combined facts, moved facts, summaries, vendor copy) follow the decision rules in the reference.
4. **Write the report** to `<draft>-audit.md` using the reference template, and give a summary table in the reply.

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `list_task_groups`, `create_note`, `create_task`,
`create_subtask` and `link_entities`. Tool names may carry a prefix. If
there is no such connector, skip this section silently and work exactly as
the rest of this skill says.

**When:** after step 4, once the report is written to `<draft>-audit.md` and
the summary table has been given in the reply. Skip it in single link mode,
which gives one verdict and no report. If the fix list is empty, offer the
note only.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the source audit report and for a task about
   the same work. If either exists, show it and offer to update or reuse it.
2. **Ask once, for both, before the first write,** in two or three lines:
   that you can save the source audit report as a note and create one task
   with one subtask for each of the entries in the fix list, linked to the
   note; the space and group (`list_spaces`, `list_task_groups`; suggest
   one, let the user pick); and who will be able to see the note. A new note
   is private to the user unless the tool is told otherwise: say so, and
   offer to share it with the space if teammates should read it. The user
   may take one part and drop the other. If they already answered the
   AgentTask question for this job earlier in this session, use that answer
   and don't ask again. If they say no, go on without AgentTask and don't
   ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the source audit report as delivered, and the open
   questions or next steps; write "None" if there are none.
4. **Create the task** (`create_task`, then `create_subtask` for each of the
   entries in the fix list, in the order and with the titles used in the
   source audit report), with one sentence on the goal in its description,
   and link the note to it (`link_entities`). When reusing a task, add only
   the subtasks it lacks. If the note is private and the task is not, say
   so: teammates who open the task cannot read the note.
5. **Leave everything open.** Don't assign, start or close anything.
6. **Say what was saved, created and linked,** with codes or links.

Never put secrets, keys or private customer data in a note, task or comment.
This step changes nothing else in this skill: it comes after the skill's own
result and does not replace any file or message the skill asks for. If a
call to AgentTask fails, say so in one line and carry on.

## Example

Draft: "Acme CLI supports Windows, macOS and Linux, and runs on 40 languages."

| Claim | Source | Evidence | Verdict |
|---|---|---|---|
| Windows, macOS and Linux | repo README | "Windows 10 2004+, macOS 12+, Ubuntu 22.04+" | supported |
| 40 languages | repo README | no language section found | not-found |

The second row is the common defect: not wrong, simply unsourced. Fix it by removing the number or citing a page that states it.

## Quality Bar

- every `supported` and `contradicted` verdict has a quote;
- every `not-found` names what was searched for;
- every `unreachable` names the failure (status code or timeout);
- opinion claims are listed as skipped, not silently removed;
- the fix list can be applied without re-reading the audit.

## Anti-Patterns

- A verdict without a quote, or judged from memory or a search snippet.
- Treating absence as contradiction.
- Auditing the whole article against one link.
- Editing the draft or copy-editing inside the audit; the deliverable is a report.

## Related Skills

- `research-summarizer`: starts from sources and summarises; not for auditing a finished draft.
- `meta-research`: tests whether a hypothesis is true; not per-link verification.
- `copywriting` / `md-review`: use after the audit for wording and structure.
