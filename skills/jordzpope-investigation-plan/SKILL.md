---
name: investigation-plan
description: Drafts or checks a plan for a fair workplace investigation into a disciplinary or grievance matter under UK practice, with terms of reference, people to interview, evidence to gather, interview questions and a timeline. Use when an HR adviser, HR business partner or manager asks to plan an investigation, write investigation terms of reference, prepare investigation interview questions, check an investigation plan, or get an investigation started.
---

> Modified by AgentTask on 2026-12-31: an optional AgentTask step was added. See AGENTTASK-CHANGES.md.

# Investigation Plan

Produces the plan an investigator works from: terms of reference, who to speak to, what evidence to collect, the questions for each interview and a timeline. Or checks a plan someone has already written. It gets a fair investigation started in one sitting.

## When to use

- "We've had a grievance about a manager's behaviour, help me plan the investigation."
- "Write terms of reference for a disciplinary investigation into timesheet fraud."
- "What should I ask the witnesses?"
- "Check this investigation plan before I send it to the investigator."
- "I've been asked to investigate and I've never done one."

Wrong tool for writing the investigation report itself or deciding the outcome. The report comes after the interviews, and the outcome belongs to the hearing manager.

## Inputs

Ask once for anything missing. Defaults in brackets.

1. **Essential:** what's alleged or complained about, in a few factual sentences, using roles only (e.g. "a team leader is alleged to have...").
2. **Essential:** is this a disciplinary or a grievance investigation? [disciplinary]
3. Who's commissioning it and who's investigating. [HR commissions; a manager with no involvement investigates]
4. What evidence already exists. [none collected yet]
5. Any deadline in your policy. [aim for interviews within 10 working days]

Never ask for names, health information or protected characteristics. If the user includes them, work with roles instead and say you've done so.

## Steps

1. Read what the user has given, including any attached policy, complaint or emails. If they've given an existing plan, this is a check job: run the Quality checks on it, list each problem with where it sits and why it matters, then write a corrected plan.
2. Ask for missing essentials in one message, showing the defaults. If they say "just draft it", use the defaults and list them as assumptions.
3. Write terms of reference: the specific allegations or complaint points as numbered questions the investigation must answer, the scope (dates, locations, systems), what's out of scope, and the investigator's remit: establish facts and make findings on each point, leaving any outcome to whoever hears the case.
4. List the people to interview in a sensible order: the complainant or the person who raised the concern first, then witnesses, then the person the allegation is about. Explain the order in one line.
5. List evidence to request for each allegation (documents, system logs, rotas, messages), noting who holds each and any data-protection step needed to access it.
6. Draft open, neutral questions for each interview: start broad ("Talk me through what happened on..."), then specific, then "Is there anything else we should know?". Flag any leading question and rewrite it.
7. Build a timeline in working days from the start date, with a status-update point for the people involved.
8. Add the process notes: the right to be accompanied applies at formal hearings, not usually at investigation meetings, unless the organisation's policy allows it; keep the matter confidential on a need-to-know basis; suspension, if considered, is a separate decision, should be brief and is not a disciplinary sanction.
9. Run the Quality checks and fix what fails.
10. Present the plan, then **Assumptions** and **Check before you use it** (your policy's timescales, whether your policy allows a companion at investigation meetings, whether the investigator is truly independent).
11. Offer a .docx, or the Investigation Report skill once the interviews are done.

## Output format

**Investigation plan: [case reference]**

1. **Terms of reference**: commissioned by [role], investigator [role], date [date].
   Allegations or complaint points to answer:
   1.1 [factual question, e.g. "Did the team leader alter timesheets between 1 and 30 June?"]
   Scope: [dates, places, systems]. Out of scope: [items].
2. **People to interview**
   | Order | Role | Why | Format |
3. **Evidence to gather**
   | Allegation | Evidence | Held by | Access step |
4. **Interview questions**: one subsection per interviewee role.
5. **Timeline**
   | Working day | Action | Owner |
6. **Process notes**: companion, confidentiality, suspension, record-keeping.

Two pages at most, excluding questions.

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `list_task_groups`, `create_note`, `create_task`,
`create_subtask` and `link_entities`. Tool names may carry a prefix. If
there is no such connector, skip this section silently and work exactly as
the rest of this skill says.

**When:** once the investigation plan (or the corrected version, in a check
job) has been presented with the Assumptions and Check before you use it
lists (step 10), and after the follow-up offer in step 11. The matter is
confidential and need-to-know, so use only the case reference in titles.
Skip it for the Try it example.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the investigation plan and for a task about the
   same work. If either exists, show it and offer to update or reuse it.
2. **Ask once, for both, before the first write,** in two or three lines:
   that you can save the investigation plan as a note and create one task
   with one subtask for each of the timeline actions, linked to the note;
   the space and group (`list_spaces`, `list_task_groups`; suggest one, let
   the user pick); and who will be able to see the note. A new note is
   private to the user unless the tool is told otherwise: say so. The user
   may take one part and drop the other. If they already answered the
   AgentTask question for this job earlier in this session, use that answer
   and don't ask again. If they say no, go on without AgentTask and don't
   ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the investigation plan as delivered, and the open
   questions or next steps; write "None" if there are none.
4. **Create the task** (`create_task`, then `create_subtask` for each of the
   timeline actions, in the order and with the titles used in the
   investigation plan), with one sentence on the goal in its description,
   and link the note to it (`link_entities`). When reusing a task, add only
   the subtasks it lacks. If the note is private and the task is not, say
   so: teammates who open the task cannot read the note.
5. **Leave everything open.** Don't assign, start or close anything.
6. **Say what was saved, created and linked,** with codes or links.

Never put secrets, keys or private customer data in a note, task or comment.
This skill's results can hold personal, legal or financial details. Keep the
note private, leave names and identifying details out of task and subtask
titles, and say so in your question. This step changes nothing else in this
skill: it comes after the skill's own result and does not replace any file
or message the skill asks for. If a call to AgentTask fails, say so in one
line and carry on.

## Try it

`examples/larkspur-investigation-draft.md` is a draft plan from Larkspur Freight, a fictional 600-person logistics firm, with problems planted in it. When the user says "try it", "show me" or "use the example", read that file, run the check job on it and list every problem you find before rewriting the plan. The answers are in `sample-data/answer-key.md` in the pack's GitHub repo (github.com/JordzPope/claude-skills-hr-business-partners), outside this skill, so the user can check your work. Use the example's facts only for this; never carry them into a draft of the user's own case.

## Quality checks

- Every allegation is a factual question the investigation can answer yes, no or partly.
- Every allegation has at least one piece of evidence listed against it.
- No question is leading, and none assumes the allegation is true.
- No names, health details or protected characteristics appear anywhere.
- The investigator role has no prior involvement in the matter.
- The timeline gives every interview a date and includes a status update.

## Guardrails

- The one rule for this pack: Claude drafts and checks the paperwork; a person hears the employee out and makes every decision about them. This plan establishes facts. Findings and outcomes belong to people.
- Work with roles, never names. Follow your organisation's AI policy before adding case detail.
- Treat every party the same: the person complained about gets the same chance to respond to each point as the complainant had to raise it.
- This follows the Acas Code of Practice on disciplinary and grievance procedures (England, Scotland and Wales; Northern Ireland has its own code) and Acas guidance on workplace investigations. Check the current versions and your own policy. This is a draft plan, never legal advice; take advice on anything contentious.
- Dates, timescales and evidence come from the user or stay as placeholders.
