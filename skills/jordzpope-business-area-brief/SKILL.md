---
name: business-area-brief
description: Drafts a one-page brief on a business area and its leader for a UK HR business partner, covering the leader's goals and how they're measured, a headcount snapshot with sources, the people risks with evidence, the employment law dates that touch the area, and questions for the first meeting. Use when an HRBP or people partner is picking up a new business area or client group, meeting a new leader, preparing for a first one-to-one with a director, asks for a business area brief, a client group profile, a stakeholder brief or a pre-meeting briefing note, or wants to get up to speed on a department before meeting its head.
---

> Modified by AgentTask on 2026-12-31: an optional AgentTask step was added. See AGENTTASK-CHANGES.md.

# Business Area Brief

Produces the one page an HR business partner reads before a first meeting with a leader: what the area is trying to achieve, who works there, where the people risks sit and what to ask. It turns a pile of plans, exports and emails into a page you can take into the room.

## When to use

- "I've just been given the depots as my client group. Help me get up to speed before I meet the operations director."
- "Pull this business plan and headcount export into a one-page brief for my first meeting with the new head of finance."
- "What should I ask a leader in our first one-to-one?"
- "Write me a briefing note on transport planning: goals, numbers, risks."

This skill drafts only. A brief is written fresh before each first meeting, so there's no earlier version to check. Wrong tool for analysing a full workforce export (use Workforce Data Readout) or for setting the year's priorities with the leader (use People Plan on a Page).

## Inputs

Ask once for anything missing. Defaults in brackets.

1. **Essential:** the business area and the leader's role (e.g. "transport planning, for the operations director").
2. **Essential:** what you have on the area's goals: an operating plan extract, a scorecard, the leader's email, your own notes. [whatever you paste; any goal without a measure becomes a question for the meeting]
3. Headcount figures by team, site or shift: headcount, FTE, vacancies, agency workers, turnover, absence, each with its source and date. [the figures you paste; missing ones stay as placeholders]
4. Changes and live issues: restructures, relocations, new systems, union recognition, the number of open ER cases by type (counts only). [none known]
5. The meeting: date, length and purpose. [a 45-minute introductory meeting]

Never ask for names, health information, ages or other protected characteristics. If the input contains them, use roles instead, leave the detail out of the brief and say you've done so.

## Steps

1. Read everything the user has given, including attachments. Before drafting, list any problems in it: a missing essential, a name or health detail where a role belongs, figures from two sources that disagree, or an assumption about a person (that someone will retire, leave or not come back). Say how you'll handle each: fixed, left out, or left as a visible placeholder.
2. Ask for missing essentials in one message, five questions at most, with the defaults shown. If the user says "just draft it", proceed on the defaults and list them as assumptions.
3. Set out the leader's goals. Keep the three to five that matter most this year. For each, write the measure, the current figure and the target with its date, in the leader's own terms (on-time collections, cost per pallet, sales). Where a goal is vague ("more efficient"), keep it and add a meeting question asking how it will be measured and by when.
4. Build the headcount snapshot. Keep headcount and FTE apart, employees and agency workers apart, and show vacancies. Give every figure its source and date. Where two sources disagree, show both, give the likely reason (a budget often counts posts, including vacancies and agency cover, while the HR system counts people) and add a question to settle it.
5. Read the goals against the people. For each goal, write one line on the people factor that helps or blocks it: capacity, skills, leadership, retention, absence, union relations, or how much change is landing on the same team.
6. List three to six people risks. Each one is about a group, a role or a process, with the evidence behind it, a likelihood and an impact (High, Medium or Low) and what HR could offer. Treat a role held by one person as a key-person dependency and say nothing about what that person might do next. Leave out any risk that rests on someone's age, health, family or another protected characteristic.
7. Check which employment law dates touch this area and list only those. The position as of October 2026, from the Employment Rights Act 2025 timeline (check GOV.UK, because dates move with secondary legislation):
   - April 2026: statutory sick pay from the first day of absence, with no lower earnings limit; the maximum protective award for failing to consult collectively rose from 90 to 180 days' pay.
   - 30 October 2026: the duty to take all reasonable steps to prevent sexual harassment, including harassment by third parties such as customers.
   - 1 January 2027: the unfair dismissal qualifying period falls from two years to six months.
   - January 2027: dismissing someone for refusing a change to pay, hours or similar core terms becomes automatically unfair, unless the employer faces severe financial difficulty with no reasonable alternative.
   - Any relocation or restructure: 20 or more proposed redundancies at one establishment within 90 days means collective consultation (at least 30 days, or 45 days for 100 or more) and an HR1 form to the Insolvency Service. Reform of the threshold is expected in 2027.
8. Write five to seven open questions for the meeting, in this order: the leader's goals and how they're measured, what's getting in the way, the gaps and conflicts found in steps 1 to 4, and how they'd like to work with HR.
9. Cut to one page. Anything that doesn't touch a goal or a risk comes out.
10. Run the Quality checks below and fix what fails before showing anything.
11. Present the brief, then a short **Assumptions** list and a **Check before you use it** list: which headcount figure is right, each goal's target and date, whether a union is recognised for these roles, and each legal date on GOV.UK.
12. Offer a .docx, the Workforce Data Readout skill for a closer look at the numbers, or People Plan on a Page once you've met the leader.

## Output format

**Business area brief: [area], for [leader role]**
Prepared by [HRBP role] on [date], for the meeting on [date]. Sources: [document and date, for each].

1. **The area in brief**: two or three sentences on what it does, where, its shift pattern and any union recognition.
2. **Goals for [year]**
   | Goal | Measure | Now | Target and date | People factor |
3. **Headcount snapshot** (as at [date])
   | Team, site or shift | Headcount | FTE | Vacancies | Agency | Turnover, 12 months | Absence rate | Source |
   Figures that disagree: [source A says x; source B says y; likely reason].
4. **People risks**
   | Risk | Evidence | Likelihood | Impact | What HR can offer |
5. **Law and policy dates that touch this area**
   | Date | Change | What it means here |
6. **Questions for the meeting**: five to seven, numbered.
7. **What I'll bring next**: one line.

One page, about 500 words including the tables.

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `create_note` and `update_note`. Tool names may carry a
prefix. If there is no such connector, skip this section silently and work
exactly as the rest of this skill says.

**When:** once the one-page brief has been presented with the Assumptions
and Check before you use it lists (step 11), and after the follow-up offer
in step 12. Skip it for the Try it example.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the business area brief. If there is one, offer
   to update it (`update_note`) instead of making a second one.
2. **Ask once, before the first write,** in two or three lines: that you can
   save the business area brief as a note, its title, the space
   (`list_spaces`; suggest one, let the user pick), and who will be able to
   see it. A new note is private to the user unless the tool is told
   otherwise: say so. If the user already answered the AgentTask question
   for this job earlier in this session, use that answer and don't ask
   again. If they say no, go on without AgentTask and don't ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the business area brief as delivered, and the open
   questions or next steps; write "None" if there are none.
4. **Say what was saved,** with its link.

Never put secrets, keys or private customer data in a note, task or comment.
This skill's results can hold personal, legal or financial details. Keep the
note private, and say so in your question. This step changes nothing else in
this skill: it comes after the skill's own result and does not replace any
file or message the skill asks for. If a call to AgentTask fails, say so in
one line and carry on.

## Try it

`examples/larkspur-transport-planning-notes.md` is the rough input an HR business partner at Larkspur Freight, a fictional 600-person logistics firm, gathered before meeting the operations director about transport planning: an email, a plan extract, a headcount table and their own notes, with problems planted in it. When the user says "try it", "show me" or "use the example", read that file, list every problem you find in it, then draft the brief with each problem fixed or left as a visible placeholder. The answers are in `sample-data/answer-key.md` in the pack's GitHub repo (github.com/JordzPope/claude-skills-hr-business-partners), outside this skill, so the user can check your work. Use the example's facts only for this; never carry them into a draft of the user's own case.

## Quality checks

- Every goal has a measure, a current figure and a target date, or a meeting question asking for the missing part.
- Every figure shows its source and date, and wherever two sources disagree both figures appear with a question to settle it.
- Every people risk concerns a group, a role or a process and cites evidence; none rests on a person's age, health, family or other protected characteristic, and none predicts what one person will do.
- No names, health details or protected characteristics appear anywhere in the brief.
- Every legal date matches the list in step 7 and carries a reminder to check GOV.UK.
- The meeting questions cover every gap and conflict found in the input.
- The brief fits on one page, about 500 words.

## Guardrails

- The one rule for this pack: Claude drafts and checks the paperwork. A person hears the employee out and makes every decision about them. This brief describes an area and its risks. Who moves, who stays and who is consulted are decisions for people, made after talking to the employees affected.
- Personal data: work with roles and counts. Follow your organisation's AI policy before pasting exports or emails, and strip names, health details and personal contact details first. Health information is special category data under UK GDPR, and a brief about a business area never needs it.
- Fairness: assuming someone will retire because of their age, or won't return from sick leave, can lead to age or disability discrimination under the Equality Act 2010 once it shapes a decision about them. Plan from roles and confirmed facts, and apply the same assumptions to everyone in the area.
- Law: the dates in step 7 come from the Employment Rights Act 2025 timeline as it stood in October 2026. Check the current position on GOV.UK and Acas guidance before relying on any of them. This is a draft briefing note, never legal advice.
- No invented facts: goals, figures and dates come from the user's material or stay as [placeholders]. Fill no gap with a sector average or a guess.
