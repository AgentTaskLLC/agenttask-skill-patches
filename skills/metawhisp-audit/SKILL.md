---
name: audit
parent: best-aeo-skill
description: Run a full GEO audit on a URL. Computes 0-100 composite score across Technical/Citability/Schema/Entity vectors. Returns confidence-labeled findings. Use when the user asks to "audit", "check", "diagnose", or "score" a website's AI search visibility.
---

> Modified by AgentTask on 2026-12-31: missing audit scripts added, calls to a separate bestaeo command removed. See AGENTTASK-CHANGES.md.

# audit — sub-skill

Diagnose a URL's AI search visibility. Returns a 0–100 composite GEO Score with ranked, confidence-labeled findings.

## When to invoke
- "Audit https://example.com"
- "Run a GEO audit on my site"
- "Why isn't my site cited by ChatGPT?"
- "Check my AI search visibility"

## Inputs
- `--url <URL>` (required) — single page audit
- Several pages: run the command once per page, and ask first when there are more than 10
- `--profile [default|saas|ecommerce|publisher|local|agency|devtools|academic]`
- `--format [terminal|markdown|json]`

## Outputs
- Composite GEO Score (0-100) with band classification (Excellent/Good/Foundation/Critical)
- Per-vector breakdown
- Ranked findings with severity × confidence × projected impact
- A plain fix description for each finding

## Run
```bash
python3 "<this skill's folder>/scripts/audit.py" --url https://example.com --profile saas
```

## Implementation
See `scripts/audit.py`. It needs Python 3 and no packages. It fetches only the page being audited and that site's robots.txt and llms.txt. If it cannot run, read the page and those two files yourself and report per vector without a number.

This skill reports only. It changes nothing on the site.

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `list_task_groups`, `create_note`, `create_task`,
`create_subtask` and `link_entities`. Tool names may carry a prefix. If
there is no such connector, skip this section silently and work exactly as
the rest of this skill says.

**When:** once the audit has run and the user has seen the GEO Score, the
per-vector breakdown and the ranked findings with their fix descriptions. If
several pages were audited, ask once after the last one, not after each
page.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the GEO audit report and for a task about the
   same work. If either exists, show it and offer to update or reuse it.
2. **Ask once, for both, before the first write,** in two or three lines:
   that you can save the GEO audit report as a note and create one task with
   one subtask for each of the critical and high-severity findings, linked
   to the note; the space and group (`list_spaces`, `list_task_groups`;
   suggest one, let the user pick); and who will be able to see the note. A
   new note is private to the user unless the tool is told otherwise: say
   so, and offer to share it with the space if teammates should read it. The
   user may take one part and drop the other. If they already answered the
   AgentTask question for this job earlier in this session, use that answer
   and don't ask again. If they say no, go on without AgentTask and don't
   ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the GEO audit report as delivered, and the open
   questions or next steps; write "None" if there are none.
4. **Create the task** (`create_task`, then `create_subtask` for each of the
   critical and high-severity findings, in the order and with the titles
   used in the GEO audit report), with one sentence on the goal in its
   description, and link the note to it (`link_entities`). When reusing a
   task, add only the subtasks it lacks. If the note is private and the task
   is not, say so: teammates who open the task cannot read the note.
5. **Leave everything open.** Don't assign, start or close anything.
6. **Say what was saved, created and linked,** with codes or links.

Never put secrets, keys or private customer data in a note, task or comment.
This step changes nothing else in this skill: it comes after the skill's own
result and does not replace any file or message the skill asks for. If a
call to AgentTask fails, say so in one line and carry on.
