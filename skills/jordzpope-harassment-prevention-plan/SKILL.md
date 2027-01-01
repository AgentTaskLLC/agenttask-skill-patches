---
name: harassment-prevention-plan
description: Drafts or checks a sexual harassment prevention plan for one business area under UK law, with a risk assessment, actions, owners, reporting routes and review dates, covering harassment by colleagues and by third parties such as customers, visitors, contractors and visiting drivers, for the duty to take all reasonable steps that applies from 30 October 2026. Use when an HR business partner, HR adviser or site manager asks for a harassment risk assessment, a preventative duty action plan, an all reasonable steps plan, a third-party harassment risk assessment, a harassment prevention plan for a site or team, or a check of an existing plan before it is signed off or reviewed.
---

> Modified by AgentTask on 2026-12-31: an optional AgentTask step was added. See AGENTTASK-CHANGES.md.

# Harassment Prevention Plan

Produces a prevention plan for one business area: who works there and who else comes in, the risks, the actions with an owner and a date, the reporting routes and how the plan will be reviewed. Or checks a plan that already exists. It gives an area's leadership team something specific to act on and evidence that the steps were taken.

## When to use

- "We need a harassment risk assessment for the Derby depot before the new duty starts."
- "What does 'all reasonable steps' mean for a night shift with visiting drivers?"
- "Draft a prevention plan for the customer service team at head office."
- "Check our harassment action plan against the new rules."
- "Our drivers deliver to customer sites. How do we cover third-party harassment?"

Wrong tool for investigating or deciding a harassment complaint. Use Investigation Plan for the investigation; a person hears and decides the case.

## Inputs

Ask once for anything missing. Defaults in brackets.

1. **Essential:** the area: site, team or function, headcount, shifts and hours, and who else is present (customers, visitors, contractors, agency workers, visiting drivers, staff working at customer sites).
2. **Essential:** what already exists: policy, reporting routes, training, any earlier risk assessment. [a policy exists; reports go to line managers or HR; no area-level risk assessment yet]
3. Known features of the area: night or lone working, social events, alcohol, shared welfare areas, remote yards or car parks, teams where one sex is heavily in the majority. [Claude prompts with the risk factors in step 4]
4. Anonymised totals of concerns raised in the last 12 months, by type and route. [none shared]
5. Plan owner and review cycle. [the area's most senior manager owns it, the HR business partner supports, review every 12 months and after any complaint]
6. Staff views: survey results, focus groups, union or staff rep input. [none yet]

Never ask for details of individual complaints, the names or roles of anyone involved in one, or anyone's protected characteristics. Work with totals and themes. If the user gives case details, turn them into a theme and say you've done so.

## Steps

1. Read what the user has given, including any attached policy, earlier plan or survey results. If they've given an existing plan or risk assessment, this is a check job: run the Quality checks on it, list each problem with where it sits and why it matters, then write a corrected plan.
2. Ask for missing essentials in one message, five questions at most, showing the defaults. If they say "just draft it", use the defaults and list the assumptions.
3. State the standard at the top. Employers have had a duty to take reasonable steps to prevent sexual harassment of their employees since 26 October 2024 (Worker Protection (Amendment of Equality Act 2010) Act 2023). From 30 October 2026 the Employment Rights Act 2025 raises it to **all** reasonable steps and makes employers liable for harassment of their employees by third parties, such as customers, contractors and visitors. That third-party liability covers harassment related to any protected characteristic, which is wider than the sexual harassment duty, so the plan covers both. A tribunal can increase compensation by up to 25% where a sexual harassment claim succeeds and the duty was breached. Tell the user to confirm the commencement position on GOV.UK and to use the current EHRC guidance on the preventative duty.
4. Profile the area: who works there, when and where, and every kind of third party who comes in or whom staff meet elsewhere. Use the risk factors the EHRC guidance describes as prompts, and include only those that apply: power imbalances (who controls rotas, overtime or permanent contracts), lone or night working, contact with third parties, social events and alcohol, workers on insecure or agency contracts, teams where one sex is heavily in the majority, isolated or poorly lit places, shared welfare and changing facilities. Describe situations and groups, never individuals.
5. Write the risk assessment. One row per risk: who could be harmed, by whom, where and when; the controls already in place; a rating of high, medium or low with a one-line reason. Give each type of third party its own row, including staff working on other organisations' premises.
6. Write the actions. Every risk gets at least one. Each action says exactly what will be done, has a single owner by role, a due date, and the evidence that will show it happened (an attendance record, a signed contract clause, a photo of new lighting). Rewrite vague actions such as "raise awareness" or "remind staff" into steps someone can check. Across the plan, cover what the EHRC guidance expects: a policy people know about, training for staff and for managers who receive reports, reporting routes, fair handling of complaints, terms and signage for third parties, and monitoring.
7. Set out the reporting routes in a table. Check that at least one route bypasses the line management chain, one allows anonymous reports, and one is open during every shift the area works. Add a route for staff to report harassment by third parties, including at customer sites.
8. Set monitoring and review: anonymised measures (concerns raised by type and route, time to resolve, training completion, survey questions on safety and speaking up), who sees them and how often, a next review date within 12 months, and the events that trigger an early review (a complaint, a new site or shift, a significant change in who visits).
9. Remove anything that could identify a person. In a small team, a role plus a shift plus a month can identify someone. Turn past cases into themes ("concerns about comments in the welfare block").
10. Run the Quality checks and fix what fails.
11. Present the plan, then **Assumptions** and **Check before you use it**: the current EHRC guidance and GOV.UK position, that each owner has agreed their actions and dates, your policy and reporting routes, and whether you've consulted recognised unions or staff reps.
12. Offer a .docx, a one-page staff version on how to report, or a plan for the next area.

## Output format

**Harassment prevention plan: [area]** · Owner: [role] · Prepared by [role], [date] · Next review: [date]

1. **Standard and scope:** one paragraph from step 3, naming the area and what's in scope (colleagues and third parties).
2. **Area profile:** [people, shifts, locations], [third parties present or met elsewhere], [risk factors that apply].
3. **Risk assessment**
   | # | Risk: who, by whom, where, when | Existing controls | Rating and reason |
4. **Actions**
   | # | Action | Risks addressed | Owner (role) | Due | Evidence it's done |
5. **Reporting routes**
   | Route | Who receives it | Available when | Anonymous? |
6. **Monitoring:** [measure], [who sees it], [how often].
7. **Review:** next review [date]; early review if [triggers]; signed off by [role] on [date].

Two pages at most, excluding the tables.

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `list_task_groups`, `create_note`, `create_task`,
`create_subtask` and `link_entities`. Tool names may carry a prefix. If
there is no such connector, skip this section silently and work exactly as
the rest of this skill says.

**When:** once the prevention plan (or the corrected version, in a check
job) has been presented with the Assumptions and Check before you use it
lists (step 11), and after the follow-up offer in step 12. Skip it for the
Try it example.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the harassment prevention plan and for a task
   about the same work. If either exists, show it and offer to update or
   reuse it.
2. **Ask once, for both, before the first write,** in two or three lines:
   that you can save the harassment prevention plan as a note and create one
   task with one subtask for each of the prevention actions, linked to the
   note; the space and group (`list_spaces`, `list_task_groups`; suggest
   one, let the user pick); and who will be able to see the note. A new note
   is private to the user unless the tool is told otherwise: say so. The
   user may take one part and drop the other. If they already answered the
   AgentTask question for this job earlier in this session, use that answer
   and don't ask again. If they say no, go on without AgentTask and don't
   ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the harassment prevention plan as delivered, and the
   open questions or next steps; write "None" if there are none.
4. **Create the task** (`create_task`, then `create_subtask` for each of the
   prevention actions, in the order and with the titles used in the
   harassment prevention plan), with one sentence on the goal in its
   description, and link the note to it (`link_entities`). When reusing a
   task, add only the subtasks it lacks. If the note is private and the task
   is not, say so: teammates who open the task cannot read the note.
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

`examples/larkspur-prevention-plan-draft.md` is a draft prevention plan for the Derby depot at Larkspur Freight, a fictional 600-person logistics firm, with problems planted in it. When the user says "try it", "show me" or "use the example", read that file, run the check job on it and list every problem you find before rewriting the plan. The answers are in `sample-data/answer-key.md` in the pack's GitHub repo (github.com/JordzPope/claude-skills-hr-business-partners), outside this skill, so the user can check your work. Use the example's facts only for this; never carry them into a draft of the user's own case.

## Quality checks

- Every risk has at least one action, and every action has one owner by role, a due date and evidence it's done.
- Each type of third party present in the area, or met by staff elsewhere, has its own risk row and at least one action.
- At least one reporting route bypasses the line management chain, one allows anonymous reports, and one is open during every shift the area works.
- Every action is specific enough for someone to confirm it happened; none rests on "raise awareness", "remind staff" or a group such as "all managers" as owner.
- No one can be identified from the plan, including anyone involved in a past concern.
- The plan names the "all reasonable steps" standard, has a next review date within 12 months, and lists what triggers an early review.

## Guardrails

- The one rule for this pack: Claude drafts and checks the paperwork. A person hears the employee out and makes every decision about them. This plan sets out steps for managers to take; any concern someone raises goes through your grievance or disciplinary process, where a person hears it and decides.
- Work with totals and themes, never case details. Follow your organisation's AI policy before pasting survey results or complaint data.
- Write risks about situations and behaviour, never about a group defined by a protected characteristic as likely harassers. Apply the same standard to everyone, whatever their seniority, and to agency workers and contractors' staff.
- This follows the Equality Act 2010 as amended by the Worker Protection (Amendment of Equality Act 2010) Act 2023 and the Employment Rights Act 2025, and the EHRC's guidance on sexual harassment and harassment at work and on the preventative duty. Check the current EHRC guidance and the commencement position on GOV.UK. This is a draft plan, never legal advice.
- Headcounts, dates, owners and figures come from the user or stay as placeholders.
