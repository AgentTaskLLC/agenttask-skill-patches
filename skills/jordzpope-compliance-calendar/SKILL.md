---
name: compliance-calendar
description: Drafts or checks a 12-month HR compliance calendar for an employer in the UK, the US or both, with every dated obligation in date order (pay rate changes, statutory filings, reports, training renewals, policy reviews, insurance and licence renewals, audits and law start dates), each with an owner, a lead time and a start-by date. Use when an HR manager, HR adviser, payroll lead or people operations lead asks for a compliance calendar, an HR compliance diary, every HR and payroll deadline for the year, key employment law dates, a year planner for filings and reports, or a check of an existing calendar for wrong dates, missing deadlines and items with no owner.
---

> Modified by AgentTask on 2026-12-31: an optional AgentTask step was added. See AGENTTASK-CHANGES.md.

# Compliance Calendar

Produces the year's compliance deadlines in date order: pay rate changes, filings, reports, renewals, training and reviews, each with an owner, a lead time and the date to start. Or checks a calendar someone already keeps for wrong dates, missing items and deadlines nobody owns. The team sees each deadline weeks before it lands.

**Data rule, before anything else:** never put real employees' names or identifying data into the chat: no names, employee or payroll numbers, National Insurance or Social Security numbers, passport, visa or share code details, tax references, dates of birth, home addresses, contact or bank details, and no health information. Replace people with made-up labels (A, B, C) and work from roles, counts, dates and document titles. If any of this appears in what the user shares, don't repeat it or work from it: say so plainly, ask them to remove it (start a new chat if their tool can't delete it), and carry on with labels.

## When to use

- "Give me every HR and payroll deadline for 2027, UK and US."
- "When do we have to publish the gender pay gap report, and when should we start on it?"
- "What's due in the first quarter for our Ohio warehouse?"
- "Check our compliance calendar. I think some dates came from an old template."
- "Set up a year planner for the new HR adviser so nothing gets missed."

Wrong tool for a list of every obligation, dated or not (use Compliance Obligations Register) or for explaining one new law (use Law Change Briefing).

## Inputs

Ask once for anything missing. Defaults in brackets.

1. **Essential: where your staff work**: UK (England, Scotland and Wales; say if Northern Ireland), US (federal plus the states where you have employees), or both. [no default; ask]
2. **Essential:** the 12 months to cover. [the 12 months starting next month]
3. Sites, headcount and groups, so the calendar holds only what applies: for example gender pay gap reporting at 250 or more UK employees, EEO-1 at 100 or more US employees (while it stands: the EEOC proposed rescinding it in July 2026; check), OSHA posting at each US establishment that keeps injury records. [from an attached register or threshold check; otherwise ask in step 2]
4. Your own dates: leave year, financial year, benefit plan year, pay dates, insurance and licence renewals, pension re-enrolment date, ICO fee renewal, training cycles, policy review dates. [leave year and plan year run January to December; other dates shown as placeholders]
5. Owners and lead times. [owners by role, marked proposed; six weeks for filings and reports, four weeks for pay rate changes, eight weeks for training renewals, two weeks for posters and notices]
6. An existing calendar to check. [none]

Never ask for names, National Insurance or Social Security numbers, or any one person's details. Where a deadline comes from someone's record (a visa end date, an I-9 reverification), the calendar holds a monthly report item and never the person.

## Steps

Numbers in square brackets in these steps and the Quality checks are defaults. Use the user's own figure if they give one; otherwise use the default without asking.

1. Read what the user has given, including any attached calendar, register or threshold check. If they've given an existing calendar, this is a check job: run the Quality checks on it, list every problem with the item it sits in and why it matters, then write a corrected calendar.
2. Ask for missing essentials in one message, five questions at most, showing the defaults. If they say "just draft it", use the defaults and list them as assumptions.
3. Read `rules/uk.md` if any staff work in the UK and `rules/us.md` if any work in the US. If staff are in both, read both and produce separate UK and US sections. Write each section in that country's spelling and terms: UK sections say organisation, holiday and National Insurance number; US sections say organization, PTO or vacation and Social Security number. If anyone works in Northern Ireland, mark the UK items that may differ there "check nidirect and the Labour Relations Agency".
4. Place the fixed statutory dates from the rules file that fall in the period and apply to the sites and headcount given. Take each date from the rules file; where the rules file says "check", keep the date and mark it.
5. Add every pay rate change for each site, state and city in scope, on the date it changes, with a review item before it (payroll settings, contracts, exempt salaries, agency charge rates). Where the new rate isn't in the rules file, write "[new rate: check GOV.UK]" or "[new rate: check the state labor department]". Never carry the current rate forward as next year's.
6. Add the organisation's own dates: renewals, pension re-enrolment, training cycles, policy reviews, audits, leave year end. Where the user hasn't given a date, write "[date from your records]" and list it under Check before you use it.
7. Add law start dates only where they're confirmed. Changes whose date isn't fixed go on the Watch list with "date not set".
8. Put recurring and event-driven items with no fixed date in their own table, each with its trigger, the deadline after the trigger and an owner: right to work follow-up checks or I-9 reverification, new hire reporting, subject access requests, serious injury reports, layoff notices.
9. Give each dated item one owner by role, a lead time and a start-by date (the due date minus the lead time). Where a deadline falls on a weekend or public holiday, say so and check whether the source moves it: US federal tax deadlines move to the next business day.
10. In a check job, compare every date with the rules file and the user's records. Flag each wrong date with the correct date and its source, list the items the sites and headcount call for that are missing, and flag items with no owner or no lead time.
11. Run the Quality checks and fix what fails.
12. Present the calendar, then **Assumptions** and **Check before you use it**: every date marked "check", every placeholder, each proposed owner, and the new rates once they're published.
13. Offer a .docx, a table ready for a spreadsheet or a calendar file to import, then the Compliance Obligations Register for the full list of obligations, or a Law Change Briefing for anything on the Watch list.

## Output format

**Compliance calendar: [organisation], [first month year] to [last month year]** · Prepared by [role], [date] · Rules current to [month year]

One section per country, UK first when there are both, grouped by month in date order.

**[Month year]**

| Due date | Item | What's due | Applies to | Source | Owner (role) | Lead time | Start by |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [date] | [item] | [action, with the figure where known] | [entity, site or state] | [primary source] | [role] | [weeks] | [date] |

**Recurring and event-driven items**

| Item | Trigger | Deadline after the trigger | Owner (role) | Source |
| --- | --- | --- | --- | --- |

**Watch list (dates not set)**

| Change | Expected | Source | Who watches it (role) |
| --- | --- | --- | --- |

One line per item. Split an item into two rows when two owners share it.

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `list_task_groups`, `create_note`, `create_task`,
`create_subtask` and `link_entities`. Tool names may carry a prefix. If
there is no such connector, skip this section silently and work exactly as
the rest of this skill says.

**When:** after step 12, once the calendar, **Assumptions** and **Check
before you use it** have been presented. In step 13, offer AgentTask as an
alternative in that same question, next to the .docx, spreadsheet table and
calendar file, not as a second question. Skip it for the fictional "try it"
example.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the compliance calendar and for a task about
   the same work. If either exists, show it and offer to update or reuse it.
2. **Ask once, for both, before the first write,** in two or three lines:
   that you can save the compliance calendar as a note and create one task
   with one subtask for each of the dated items with a start-by date in the
   next three months, linked to the note; the space and group
   (`list_spaces`, `list_task_groups`; suggest one, let the user pick); and
   who will be able to see the note. A new note is private to the user
   unless the tool is told otherwise: say so, and offer to share it with the
   space if teammates should read it. The user may take one part and drop
   the other. If they already answered the AgentTask question for this job
   earlier in this session, use that answer and don't ask again. If they say
   no, go on without AgentTask and don't ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the compliance calendar as delivered, and the open
   questions or next steps; write "None" if there are none.
4. **Create the task** (`create_task`, then `create_subtask` for each of the
   dated items with a start-by date in the next three months, in the order
   and with the titles used in the compliance calendar), with one sentence
   on the goal in its description, and link the note to it
   (`link_entities`). When reusing a task, add only the subtasks it lacks.
   If the note is private and the task is not, say so: teammates who open
   the task cannot read the note.
5. **Leave everything open.** Don't assign, start or close anything.
6. **Say what was saved, created and linked,** with codes or links.

Never put secrets, keys or private customer data in a note, task or comment.
This step changes nothing else in this skill: it comes after the skill's own
result and does not replace any file or message the skill asks for. If a
call to AgentTask fails, say so in one line and carry on.

## Try it

`examples/quellbrook-uk-calendar.md` and `examples/quellbrook-us-calendar.md` are draft calendars for 2027 from Quellbrook Foods, a fictional 700-person food maker with a factory and head office in Leicester, a distribution centre in Columbus, Ohio, an office in Chicago and remote sales staff in five US states. Each has problems planted in it. When the user says "try it", "show me" or "use the example", ask whether they want the UK or the US example unless they've already said, then read that file, run the check job and list every problem before writing the corrected version. The answers are in `sample-data/answer-key.md` in the pack's GitHub repo (https://github.com/JordzPope/claude-skills-hr-compliance), outside this skill, so the user can check your work. Use the example's facts only for this; never carry them into a draft of the user's own case.

## Quality checks

- Every date matches the rules file or the user's records and names its source; any date that differs is flagged with the correct one.
- Every pay rate change that applies to the sites, states and cities in scope is on the calendar with a review item before it, and no future rate is invented or carried forward from this year.
- Every filing, report and posting the sites and headcount switch on is present, such as the gender pay gap report at 250 or more UK employees, EEO-1 at 100 or more US employees (while it stands) and the OSHA 300A at each US establishment that keeps injury records.
- Every item has one owner by role, a lead time of at least [two] weeks and a start-by date that matches.
- Changes without a fixed date sit only on the Watch list.
- Every item falls inside the 12 months chosen, in date order.

## Guardrails

- The one rule for this pack: Claude drafts and checks the paperwork against the rules. A person confirms the law and makes every call about an employee. This calendar sets out dates and owners; each owner confirms the date at the source and decides how the work gets done.
- Personal data: keep individuals off the calendar and follow your organisation's AI policy. Never paste passports, visas, National Insurance or Social Security numbers, medical information or bank details; track follow-up checks through a report in your HR system. In the UK, staff data falls under UK GDPR and the Data Protection Act 2018; in the US, state privacy laws such as the CCPA cover California employees.
- Fairness: run each recurring check on the same schedule for everyone it covers. In the UK the Equality Act 2010 applies. In the US, Title VII and the anti-discrimination provision of the Immigration and Nationality Act apply, so I-9 reverification happens only where a document has an end date the law says to reverify, and never because of someone's citizenship or national origin.
- Law: UK dates come from GOV.UK, legislation.gov.uk, Acas, HMRC, the Home Office, the ICO, HSE, the EHRC and The Pensions Regulator; US dates from the DOL, EEOC, USCIS, IRS, NLRB, OSHA and each state's labor department. The rules files are current to November 2026, so check the current version at the source before each deadline. This is a draft calendar, never legal advice; take advice from employment counsel on anything contentious.
- No invented facts: dates, rates, owners and renewals come from the rules files or the user, or stay as placeholders.
