---
name: onboarding-compliance-checklist
description: Drafts or checks the compliance checklist for a new starter's first week, by site and country, listing every check, form, notice and record with an owner, a deadline and the rule behind it. UK: right to work before the start, the written statement on or before day one, pension auto-enrolment, P45 or starter checklist, health and safety induction, night worker health assessments and food hygiene. US: Form I-9 within the federal deadlines, W-4 and state withholding forms, new hire reporting, required notices, state harassment training and OSHA training before forklift work. Use when an HR manager, HR adviser, HR generalist, onboarding coordinator or people operations lead asks for a new hire checklist, a new starter compliance checklist, onboarding paperwork for a site or state, what forms a new employee needs in week one, or to check an onboarding checklist before it's used.
---

> Modified by AgentTask on 2026-12-31: an optional AgentTask step was added. See AGENTTASK-CHANGES.md.

# Onboarding Compliance Checklist

Produces the checklist for a new starter's first week at one site: every check, form, notice and record the law requires, with an owner, a deadline and the rule behind each, plus the items that start in week one and fall due later. Or checks a checklist someone already uses. It stops the late right to work check, the missing written statement or the late Form I-9 before it happens.

**Data rule, before anything else:** never put real employees' names or identifying data into the chat: no names, employee or payroll numbers, National Insurance or Social Security numbers, passport, visa or share code details, tax references, dates of birth, home addresses, contact or bank details, and no health information. Replace people with made-up labels (A, B, C) and work from roles, counts, dates and document titles. If any of this appears in what the user shares, don't repeat it or work from it: say so plainly, ask them to remove it (start a new chat if their tool can't delete it), and carry on with labels.

## When to use

- "We're hiring 30 operatives for the night shift. What has to happen before and in their first week?"
- "Build a new hire checklist for our warehouse in Ohio."
- "We've just hired our first remote employee in New York. What forms and notices do they need?"
- "Check our onboarding checklist before peak hiring starts."
- "What's the deadline for the I-9 and the new hire report?"

Wrong tool for auditing checks already done (use Work Eligibility Audit) or for checking the offer itself (use Offer and Contract Check).

## Inputs

Ask once for anything missing. Defaults in brackets.

1. **Essential: where your staff work:** UK (England, Scotland and Wales; say if Northern Ireland), US (federal plus the states where you have employees), or both. For this skill, name the site, and for a remote US employee, their home state. [no default; ask]
2. **Essential:** the role or roles starting there: job type, hours or shift (including nights), full or part time; US: hourly or salaried, exempt or non-exempt. [one full-time role on day shifts]
3. Headcount and set-up where a rule depends on it: UK pension postponement or not; US headcount by state, and whether you use E-Verify. [UK: no postponement; US: ask only where a rule in the rules file turns on it]
4. Who does what. [HR adviser or HR generalist for checks and forms; line manager for induction; payroll lead for payroll; site safety lead for safety training]
5. Risks in the work: night work, driving, forklifts or other machinery, food handling, chemicals, under-18s, home working. [only what the role suggests; listed as assumptions]

Never ask for the starter's name, documents, National Insurance number, Social Security number, bank details, health or any protected characteristic. The checklist describes the process; the data goes into payroll and HR systems, never into the checklist or the chat.

## Steps

1. Read what the user has given, including any attached checklist, offer template or induction plan. If they've given an existing checklist, this is a check job: run the Quality checks on it, list every problem with where it sits and why it matters, including legal items that are missing, then write a corrected checklist.
2. Ask for missing essentials in one message, five questions at most, showing the defaults. If they say "just draft it", use the defaults and list the assumptions.
3. Read `rules/uk.md` for a UK site and `rules/us.md` for a US site. If the user has sites in both, read both and write separate UK and US checklists. Write each in that country's spelling and terms (UK: organisation, holiday, right to work check, National Insurance number; US: organization, PTO or vacation, Form I-9, Social Security number). If today is more than six months after the date at the top of a rules file, say so at the top of the checklist. For a Northern Ireland site, note where its employment law differs and point to nidirect.
4. Sort every item into four blocks: **Before day one**, **Day one**, **Week one**, and **Starts in week one, due later** (for example, the UK pension letter within six weeks, the rest of the written statement within two months, California harassment training within six months).
5. Add the country items from the rules file: UK right to work check, written statement, payroll and HMRC, pension assessment and enrolment, health and safety training; US Form I-9, W-4, the state withholding form, new hire reporting, health coverage notices, posters and the FLSA classification.
6. Add the site items: the state's own forms, notices and training; the safety items the work needs (night worker health assessment, forklift training and evaluation before operating, hazard communication, driving licence checks, food hygiene and fitness to work, display screen assessments for home workers).
7. For each item, give what it is, the rule and its source (or "policy" for your own extras), an owner role, the deadline written as a date rule ("before the start date", "by the end of day one", "within three business days of the first day", "within 20 days of hire"), and where the record is kept.
8. Ask every starter for documents the same way. The checklist points to the official list of acceptable documents and lets the starter choose; it never names a document they must bring.
9. For each item that collects personal data (bank details, National Insurance or Social Security number, a health questionnaire), say where it goes and who sees it. Health questionnaires go only to occupational health or the person who needs the answers.
10. State the condition on every conditional item: E-Verify if enrolled or a state requires it, FMLA notice at 50 or more employees, state harassment training where the state requires it, a criminal record check only for eligible roles. Mark your own policy items so the legal ones stay distinct.
11. Run the Quality checks and fix what fails.
12. Present the checklist, then **Assumptions** and **Check before you use it**: the current rules for each state or nation, headcount thresholds, your pension scheme set-up, and any site risk you haven't covered.
13. Offer a .docx, a one-page version for line managers, or the Work Eligibility Audit skill to check the right to work or Form I-9 records once starters are in.

## Output format

**Onboarding compliance checklist: [site], [UK / US: state], [role type], first day [date]**

One table per block (Before day one; Day one; Week one; Starts in week one, due later):

| # | Item | Rule (source) or policy | Owner | Deadline | Record kept in | Done |
| --- | --- | --- | --- | --- | --- | --- |

Then:
- **Conditional items:** each with its condition, and whether it applies here.
- **Personal data:** what's collected, where it goes, who sees it.
- **Assumptions** and **Check before you use it.**

One checklist per site. A remote employee gets a checklist for their home state. Two pages per site at most.

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `list_task_groups`, `create_note`, `create_task`,
`create_subtask` and `link_entities`. Tool names may carry a prefix. If
there is no such connector, skip this section silently and work exactly as
the rest of this skill says.

**When:** after step 13, once the checklist, its assumptions and the "Check
before you use it" list have been shown and the user has answered the offer
of other formats. Name the site and role type in the titles, never a new
starter. Skip it for a run on the fictional Quellbrook example.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the onboarding compliance checklist and for a
   task about the same work. If either exists, show it and offer to update
   or reuse it.
2. **Ask once, for both, before the first write,** in two or three lines:
   that you can save the onboarding compliance checklist as a note and
   create one task with one subtask for each of the legally required
   checklist items, linked to the note; the space and group (`list_spaces`,
   `list_task_groups`; suggest one, let the user pick); and who will be able
   to see the note. A new note is private to the user unless the tool is
   told otherwise: say so, and offer to share it with the space if teammates
   should read it. The user may take one part and drop the other. If they
   already answered the AgentTask question for this job earlier in this
   session, use that answer and don't ask again. If they say no, go on
   without AgentTask and don't ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the onboarding compliance checklist as delivered, and
   the open questions or next steps; write "None" if there are none.
4. **Create the task** (`create_task`, then `create_subtask` for each of the
   legally required checklist items, in the order and with the titles used
   in the onboarding compliance checklist), with one sentence on the goal in
   its description, and link the note to it (`link_entities`). When reusing
   a task, add only the subtasks it lacks. If the note is private and the
   task is not, say so: teammates who open the task cannot read the note.
5. **Leave everything open.** Don't assign, start or close anything.
6. **Say what was saved, created and linked,** with codes or links.

Never put secrets, keys or private customer data in a note, task or comment.
This step changes nothing else in this skill: it comes after the skill's own
result and does not replace any file or message the skill asks for. If a
call to AgentTask fails, say so in one line and carry on.

## Try it

There are two fictional draft checklists from Quellbrook Foods, a 700-person food maker with sites in the UK and the US, each with problems planted in it: `examples/quellbrook-uk-starter-checklist.md` (production and hygiene operatives at the Leicester factory) and `examples/quellbrook-us-new-hire-checklist.md` (warehouse associates at the Columbus, Ohio warehouse). When the user says "try it", "show me" or "use the example", ask whether they want the UK or the US example unless they've already said, then read that file, run the check job on it and list every problem you find before writing the corrected checklist. The answers are in `sample-data/answer-key.md` in the pack's GitHub repo (https://github.com/JordzPope/claude-skills-hr-compliance), outside this skill, so the user can check your work. Use the example's facts only for this; never carry them into a draft of the user's own case.

## Quality checks

- Every item has an owner (a role), a deadline written as a date or a date rule, and a source (the rule, or "policy").
- Every legal deadline matches the rules file: UK right to work check before employment starts and the written statement on or before day one; US Form I-9 Section 1 by the end of day one and Section 2 within three business days; new hire reporting within the state's deadline.
- Each site's checklist carries that site's own items: the state withholding form and notices for that state, and the safety items the work needs (night work, forklifts, driving, food handling).
- UK pension: eligible jobholders are enrolled automatically from their first day, or a postponement notice goes within six weeks; nothing relies on the starter asking to join.
- No item tells a starter which identity or right to work documents to bring, and every starter is asked the same way.
- Every item that collects personal data says where the data goes and who sees it, and the checklist itself holds no personal data.
- Every conditional item states its condition (E-Verify, headcount thresholds, state training mandates, eligible roles).

## Guardrails

- The one rule for this pack: Claude drafts and checks the paperwork against the rules. A person confirms the law and makes every call about an employee. This checklist sets out the process. The people named as owners do the checks, and HR decides anything that affects a starter, such as a start date that moves because a check isn't done.
- Personal data: the checklist describes what's collected, never the data itself. Never paste passports, visas, National Insurance numbers, Social Security numbers, medical information or bank details. New starter data is personal data under UK GDPR and the Data Protection Act 2018, and health answers are special category data; in the US, state privacy laws apply, including the CCPA for California employees. Follow your organisation's AI policy.
- Fairness: every starter at a site goes through the same checks at the same stage. UK: the Equality Act 2010, and the Home Office code on avoiding discrimination in right to work checks. US: Title VII, and the anti-discrimination provision of the Immigration and Nationality Act, which makes it document abuse to tell a new hire which Form I-9 documents to bring or to ask for more than the form needs.
- Law: UK: GOV.UK and the Home Office for right to work, HMRC for payroll, The Pensions Regulator, HSE, the Food Standards Agency, the ICO and Acas. US: USCIS for the Form I-9, the IRS, the DOL, the EEOC, OSHA, and the labor department of each state where you hire. Check the current versions. This is a draft, never legal advice; take advice from employment counsel on anything contentious.
- No invented facts: sites, roles, owners and dates come from the user or stay as placeholders, and any deadline the user's policy sets is marked as policy.
