---
name: compare
parent: best-aeo-skill
description: Head-to-head GEO Score comparison vs 2-5 competitors. Detects per-vector deltas, "they have / you don't" gaps, "you have / they don't" advantages, generates action sequence to leapfrog. Use when the user asks to "compare", "benchmark vs competitors", or "how do I beat X".
---

> Modified by AgentTask on 2026-12-31: missing audit scripts added, the absent compare script replaced by steps. See AGENTTASK-CHANGES.md.

# compare — sub-skill

Run GEO audits against you + 2-5 competitor URLs. Generate delta tables and action sequences.

## When to invoke
- "Compare my site vs competitor1.com and competitor2.com"
- "How do I beat competitor X on GEO?"
- "Benchmark my AI search visibility"

## Outputs
- Per-vector delta table (you vs each competitor)
- "They have, you don't" finding list
- "You have, they don't" finding list
- Recommended action sequence to overtake (sorted by impact)

## Inputs
- Your URL
- Competitor URLs (max 5)
- Profile: default, saas, ecommerce, publisher, local, agency, devtools or academic. Use the same one for every site.

## Run
Run the audit once per site, with the same profile:

```bash
python3 "<this skill's folder>/scripts/audit.py" --url https://yoursite.com --profile saas --format json
python3 "<this skill's folder>/scripts/audit.py" --url https://competitor1.com --profile saas --format json
```

Exit code 1 can simply mean that a critical finding exists; read the JSON before calling it a failure.

Then build the comparison yourself from the JSON:

1. Table: composite score and each vector for you and each competitor, with the difference.
2. "They have, you don't": findings on your page that a competitor's page does not have.
3. "You have, they don't": the reverse.
4. Action sequence: your gaps sorted by the projected impact in the audit, easiest first when equal.

If a site blocks the request, say so and leave its cells empty. Compare like with like: home page with home page, article with article.

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `list_task_groups`, `create_note`, `create_task`,
`create_subtask` and `link_entities`. Tool names may carry a prefix. If
there is no such connector, skip this section silently and work exactly as
the rest of this skill says.

**When:** once the comparison is delivered: the table, the two gap lists and
the action sequence. Ask once for the whole comparison, not after the audit
of each site.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the competitor comparison and for a task about
   the same work. If either exists, show it and offer to update or reuse it.
2. **Ask once, for both, before the first write,** in two or three lines:
   that you can save the competitor comparison as a note and create one task
   with one subtask for each of the steps in the action sequence, linked to
   the note; the space and group (`list_spaces`, `list_task_groups`; suggest
   one, let the user pick); and who will be able to see the note. A new note
   is private to the user unless the tool is told otherwise: say so, and
   offer to share it with the space if teammates should read it. The user
   may take one part and drop the other. If they already answered the
   AgentTask question for this job earlier in this session, use that answer
   and don't ask again. If they say no, go on without AgentTask and don't
   ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the competitor comparison as delivered, and the open
   questions or next steps; write "None" if there are none.
4. **Create the task** (`create_task`, then `create_subtask` for each of the
   steps in the action sequence, in the order and with the titles used in
   the competitor comparison), with one sentence on the goal in its
   description, and link the note to it (`link_entities`). When reusing a
   task, add only the subtasks it lacks. If the note is private and the task
   is not, say so: teammates who open the task cannot read the note.
5. **Leave everything open.** Don't assign, start or close anything.
6. **Say what was saved, created and linked,** with codes or links.

Never put secrets, keys or private customer data in a note, task or comment.
This step changes nothing else in this skill: it comes after the skill's own
result and does not replace any file or message the skill asks for. If a
call to AgentTask fails, say so in one line and carry on.
