---
name: talent-review-prep
description: Drafts the pre-read pack for a talent review or people review meeting, with agreed definitions of performance and potential, an evidence form for each person's line manager, evidence prompts and calibration questions for the 9-box grid, fairness rules for the room and a timed running order. It prepares the evidence and never places anyone on the grid. Use when an HR business partner or leader asks to prepare a talent review, plan a people review or talent calibration session, write talent review pre-reads, run a 9-box meeting, get calibration questions, or keep a talent discussion on evidence.
---

> Modified by AgentTask on 2026-12-31: an optional AgentTask step was added. See AGENTTASK-CHANGES.md.

# Talent Review Prep

Produces the pack a leadership team works from in a talent review: definitions agreed before the meeting, an evidence form each line manager fills in, evidence prompts and calibration questions for the 9-box grid if you use one, and a timed running order. The HR business partner walks in with a meeting that runs on examples and finishes on time.

## When to use

- "We've got a talent review with the depot GMs next month. Can you build the pre-reads?"
- "Give me calibration questions for our 9-box session."
- "Last year's talent review went to whoever argued loudest. How do I keep it on evidence?"
- "Write the form managers fill in before the people review."
- "Here are my director's notes for the talent review. Turn them into a pack."

This skill drafts only. Bring notes or last year's pack and Claude lists what in them would make the review unfair or unsupported, then drafts from them. Wrong tool for placing or rating anyone, for appraisals, or for turning the review into cover for key roles: use the Succession Plan skill for that, and the Development Conversation Guide for each person's follow-up conversation.

## Inputs

Ask once for anything missing. Defaults in brackets.

1. **Essential:** who's in scope, by role and site, and how many people. [one business area's managers and team leaders]
2. **Essential:** the meeting: date, length, who attends and who chairs. [two and a half hours; the area leader chairs; the HR business partner challenges and keeps time]
3. The format. [the 9-box grid: performance against potential]
4. The review period and the performance evidence you hold. [the last 12 months; objectives, appraisal outcomes and the area's KPIs]
5. Any definition of potential your organisation already uses. [Claude drafts observable indicators for leaders to agree before the meeting]

Never ask for names (initials or employee numbers are enough), health details, reasons for absence, family circumstances, age or any other protected characteristic. If the notes include them, keep them out of the pack and say so.

## Steps

1. Read what the user has given, including attached notes, KPI exports or last year's pack. This skill drafts only, so treat notes or an old pack as input: list every problem the Quality checks would catch in them, quoting where each sits and saying why it matters, then draft from them with each problem fixed or left as a visible placeholder.
2. Ask for missing essentials in one message, five questions at most, with the defaults shown. If the user says "just draft it", use the defaults and list them as assumptions.
3. Write the purpose and scope: the people in scope by role, the review period, and the decisions the meeting takes (development priorities, moves to discuss, input to the succession plan). Put pay, disciplinary matters, health and personal circumstances out of scope.
4. Define both measures before anyone discusses a person. Performance is results and behaviours against the objectives and KPIs for the period, each with its source. Potential is three to five observable indicators, for example: took on work beyond the role and delivered it; learned a new task or system quickly; asked for feedback and acted on it; has said they want a bigger or different role, in their own words, at their last development conversation. If the user has no definition, draft these and mark them "for leaders to agree by [date]". Potential always gets a written definition, because an undefined measure gets filled with opinion.
5. Build the pre-read form the line manager fills in for each person: role, site and shift, time in role, objectives and results with sources, one dated example for each potential indicator (the situation, what they did, what happened), development done in the period, what the person has said they want next, and gaps in the evidence. Every field asks for an example or a source. None asks for a rating or a box. Give each form an owner and a return date at least [5] working days before the meeting.
6. If the 9-box grid is used, explain it in two lines so everyone reads it the same way: three columns for performance, three rows for potential, both judged against the definitions from step 4. Then write the evidence prompts for each axis, the questions a manager answers with examples before the meeting. Leave every placement blank. If the notes already place someone, move them back to "to be discussed" and turn the claim into prompts for their manager.
7. Write the calibration questions the chair or HR business partner asks in the room, each aimed at a named bias:
   - recency: "Is that the whole period, or the last month?"
   - halo and horns: "Is one strong or weak result colouring the rest?"
   - similar-to-me: "Would we read this the same way if someone with a different style had done it?"
   - visibility: "Would we say the same about someone on nights, or at a site we visit less?"
   - central tendency: "Are we putting people in the middle because we lack evidence?"
   - consistency: "Would this evidence put someone else in a different box?"
   Where evidence is missing, the outcome is "evidence needed", with an action, an owner and a date. It never defaults to a box.
8. Write the fairness rules for the room. Anyone absent for part of the period is reviewed on the time they were at work, and the reason is never discussed. Part-time hours, flexible working, shift pattern and recent leave never count against readiness for a stretch role. The chair stops any comment about pregnancy, maternity, age, health or family and brings the discussion back to the pre-read.
9. Build the running order: purpose and rules first, then each person for a fixed time [7 minutes], a break, then actions. Add up the timings and make them fit the meeting length.
10. Add what happens after: a development conversation for each person within [4] weeks, owners and dates for agreed actions, and a meeting record that holds the evidence relied on and the actions agreed. Remind leaders that anything written about a person may be read by them, for example after a subject access request.
11. Run the Quality checks below and fix what fails.
12. Present the pack, then **Assumptions** and **Check before you use it**: the definition of potential leaders agree, who sees the pre-reads and how long you keep them under your retention policy, and whether your appraisal data covers everyone in scope.
13. Offer a .docx, the Succession Plan skill to turn the outcome into role cover, or the Development Conversation Guide for the follow-up conversations.

## Output format

Use the template in `templates/talent-review-pack.md`. Four pages at most, plus one pre-read form per person. Every fact about a person, a KPI or a date comes from the user or stays as a `[square-bracket placeholder]`.

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `create_note` and `update_note`. Tool names may carry a
prefix. If there is no such connector, skip this section silently and work
exactly as the rest of this skill says.

**When:** once the talent review pack has been presented with the
Assumptions and Check before you use it lists (step 12), and after the
follow-up offer in step 13. Save only the pack, not the completed forms
about each person. Skip it for the Try it example.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the talent review pack. If there is one, offer
   to update it (`update_note`) instead of making a second one.
2. **Ask once, before the first write,** in two or three lines: that you can
   save the talent review pack as a note, its title, the space
   (`list_spaces`; suggest one, let the user pick), and who will be able to
   see it. A new note is private to the user unless the tool is told
   otherwise: say so. If the user already answered the AgentTask question
   for this job earlier in this session, use that answer and don't ask
   again. If they say no, go on without AgentTask and don't ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the talent review pack as delivered, and the open
   questions or next steps; write "None" if there are none.
4. **Say what was saved,** with its link.

Never put secrets, keys or private customer data in a note, task or comment.
This skill's results can hold personal, legal or financial details. Keep the
note private, and say so in your question. This step changes nothing else in
this skill: it comes after the skill's own result and does not replace any
file or message the skill asks for. If a call to AgentTask fails, say so in
one line and carry on.

## Try it

`examples/larkspur-talent-review-notes.md` is the operations director's notes for a talent review at Larkspur Freight, a fictional 600-person logistics firm, with problems planted in them. When the user says "try it", "show me" or "use the example", read that file, list every problem you find in the notes with where it sits and why it matters, then draft the pack from them with each problem fixed or left as a visible placeholder. The answers are in `sample-data/answer-key.md` in the pack's GitHub repo (github.com/JordzPope/claude-skills-hr-business-partners), outside this skill, so the user can check your work. Use the example's facts only for this; never carry them into a draft of the user's own case.

## Quality checks

- Performance and potential each have a written definition with observable indicators, or a placeholder for leaders to agree one by a stated date.
- Every pre-read field asks for an example with a date or a named source; none accepts a rating, label or box on its own.
- No one is placed on the grid, rated or ranked anywhere in the pack.
- Everyone in scope gets the same form and the same prompts, filled in by their own manager, including people on nights, at other sites, part-time or back from leave.
- No wording refers to pregnancy, maternity, age, health, disability, family or any other protected characteristic, or uses part-time hours or leave as a reason to hold someone back.
- Every calibration question names the bias it tests, and missing evidence leads to a dated action instead of a default placement.
- The running order's timings add up to the meeting length, and every pre-read has an owner and a return date.

## Guardrails

- The one rule for this pack: Claude drafts and checks the paperwork; a person hears the employee out and makes every decision about them. Here, Claude prepares the evidence prompts and calibration questions and never places a person on the grid. Leaders make every placement in the room, and each person's manager hears them out in a development conversation afterwards.
- Work with initials or employee numbers. Follow your organisation's AI policy before pasting appraisal or KPI data, and leave out health, absence reasons and family details.
- A talent review decides who gets stretch work, training and a path to promotion. Apply the same evidence test to everyone, never infer or mention protected characteristics, and challenge any wording you would not use about someone else with the same record.
- The Equality Act 2010 covers access to promotion, training and transfer, and the Part-time Workers (Prevention of Less Favourable Treatment) Regulations 2000 protect part-time staff. Notes about a person are personal data under UK GDPR and the Data Protection Act 2018. See Acas guidance on discrimination, GOV.UK and the ICO, and check the current versions. This is a draft pack, never legal advice.
- KPIs, dates, examples and results come from the user or stay as placeholders. Claude never writes an example of someone's work it hasn't been given.
