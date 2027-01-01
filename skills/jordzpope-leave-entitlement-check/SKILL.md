---
name: leave-entitlement-check
description: Drafts or checks a leave entitlement check for UK or US staff, worker type by worker type. For the UK it covers statutory holiday (5.6 weeks, bank holidays, part-time pro rata, irregular-hours and part-year workers at 12.07% with rolled-up holiday pay, holiday pay that includes regular overtime and premiums), Statutory Sick Pay from day one and day-one family leave; for the US, PTO and vacation (no federal paid vacation, state payout and forfeiture rules such as California's), state and city paid sick leave, FMLA eligibility and state paid family leave. Use when someone asks to check a holiday or PTO policy, work out holiday for zero-hours, bank or part-time staff, check sick pay or sick leave rules, check who qualifies for family leave or FMLA, update a leave policy for the Employment Rights Act 2025 changes, or check what leave must be paid out when someone leaves.
---

> Modified by AgentTask on 2026-12-31: an optional AgentTask step was added. See AGENTTASK-CHANGES.md.

# Leave Entitlement Check

Checks what each type of worker gets in holiday or PTO, sick leave and family leave against the law, and lists every gap with its fix. Or drafts the entitlement table from a policy or a description of current practice. It shows, worker type by worker type and state by state, where a leave policy has fallen behind the law.

**Data rule, before anything else:** never put real employees' names or identifying data into the chat: no names, employee or payroll numbers, National Insurance or Social Security numbers, passport, visa or share code details, tax references, dates of birth, home addresses, contact or bank details, and no health information. Replace people with made-up labels (A, B, C) and work from roles, counts, dates and document titles. If any of this appears in what the user shares, don't repeat it or work from it: say so plainly, ask them to remove it (start a new chat if their tool can't delete it), and carry on with labels.

## When to use

- "Can you check our holiday policy covers bank and zero-hours staff properly?"
- "SSP changed in April. Is our sickness policy up to date?"
- "We have remote employees in California, New York and Illinois. Does our PTO and sick leave policy meet each state's rules?"
- "Is a part-time warehouse associate eligible for FMLA?"
- "Check the leave section of the handbook before we reissue it."

Wrong tool for deciding whether one employee's absence is covered (a person decides that, with the facts in front of them), for rewriting the whole handbook (use the Handbook Policy Review) or for telling staff about a change (use the Policy Change Notice).

## Inputs

Ask once for anything missing. Defaults in brackets.

1. **Essential: where your staff work**: UK (England, Scotland and Wales; say if Northern Ireland), US (federal plus the states where you have employees), or both. [no default; ask]
2. **Essential:** the leave policy, pasted or attached, or a summary of what each type of worker gets now: holiday or PTO, sick leave and pay, and family leave. [no default]
3. The types of worker you have and how many of each: full-time, part-time, irregular hours (zero-hours, bank, casual), part-year, agency, apprentices, fixed-term; for the US, headcount by state and city. [full-time and part-time employees only]
4. The leave year, and how holiday or PTO accrues, carries over and is paid out on leaving. [UK: 1 January to 31 December; US: the calendar year]
5. Pay that varies: regular overtime, commission, shift or night premiums, bonuses. [none]

Never ask for any employee's medical information, fit notes, pregnancy details or reasons for absence. The check runs on the policy and the worker types. If the user pastes a named case, work from the role and say so.

## Steps

1. Read what the user has given, including attachments. If they've given an existing policy, entitlement table or leave summary, this is a check job: run the Quality checks on it, list every problem with the section where it sits and why it matters, then write a corrected version.
2. Ask for missing essentials once, in one message, five questions at most, with the defaults shown. If the user says "just draft it", proceed on the defaults and list them as assumptions.
3. Read `rules/uk.md` for UK staff and `rules/us.md` for US staff. If staff are in both countries, read both and produce separate UK and US sections. Write each section in that country's spelling and terms (UK: organisation, holiday, National Insurance number, leave year; US: organization, PTO or vacation, Social Security number, plan year).
4. List every worker type (UK) and every state and city with at least one employee (US). Each gets its own row, so no group is covered by a rule written for another.
5. UK holiday, worker type by worker type:
   - **Regular hours:** at least 5.6 weeks of the worker's normal working week (28 days for five days a week; the statutory cap is 28 days), with the sum shown. Bank holidays can count towards it if the contract says so. Part-timers get the same pro rata entitlement as comparable full-timers, including any bank holiday allowance.
   - **Irregular-hours and part-year workers** (leave years from 1 April 2024): accrual at 12.07% of hours worked each pay period. Rolled-up holiday pay is allowed for these workers only, at 12.07% of pay, shown as a separate line on the payslip.
   - **Holiday pay:** the first 4 weeks at normal pay, including regular overtime, commission, and shift or night premiums paid regularly, over a 52-week reference period for variable pay; the other 1.6 weeks can be basic pay unless the contract says more.
   - **Carry-over and leaving:** holiday lost to sickness or family leave, or because the worker wasn't given the chance to take it, carries over; accrued, untaken statutory holiday is paid on leaving.
   - **Agency workers:** holiday through the agency from day one, and the hirer's terms after 12 weeks in the same role.
6. UK sick pay: Statutory Sick Pay from the first day of sickness for every employee from 6 April 2026, with no lower earnings limit and no waiting days, at [check the current SSP rate on GOV.UK] or 80% of average weekly earnings if lower, for up to 28 weeks. Check any company sick pay scheme separately.
7. UK family leave: for each type of leave, show the right to the leave and the right to pay separately, because several leaves are day-one rights while their pay still needs 26 weeks' service and earnings at the lower earnings limit. From 6 April 2026, paternity leave and unpaid parental leave are day-one rights. Include compulsory maternity leave (4 weeks for factory workers).
8. US PTO or vacation: no federal law requires it, so the policy governs, within each state's rules on forfeiture ("use it or lose it") and payout on leaving. California bans forfeiture of earned vacation and requires payout; Illinois requires payout of earned vacation. Check each state on the list.
9. US sick leave: for each state and city, compare the policy's accrual or front-loaded amount, carry-over and permitted uses (family members, safe time) with the law's minimum. A PTO bank can count only if it meets every rule for that state.
10. US family leave: FMLA (employer coverage at 50 employees; employee eligibility at 12 months, 1,250 hours in the last 12 months and 50 employees within 75 miles, with no full-time condition), state job-protected leave such as California's CFRA, state paid family leave programs such as California's and New York's, and pregnancy accommodation under the Pregnant Workers Fairness Act.
11. For each gap, give the rule, the worker type or state, how many people it covers, the policy fix, and who acts. Mark any holiday pay, SSP or PTO payout owed for payroll to size.
12. Run the Quality checks below and fix what fails before showing anything.
13. Present the check, then **Assumptions** and **Check before you use it**: headcount by state and site, how variable pay is actually paid, each rule and rate on the live source, and anything Northern Ireland changes.
14. Offer a .docx, the Policy Change Notice to tell staff what's changing, or the Working Hours Review for the same groups.

## Output format

**Leave entitlement check: [organisation], [date]**

**UK**

| Worker type | People | Holiday (sum) | Holiday pay | Sick pay | Family leave | Result |
| --- | --- | --- | --- | --- | --- | --- |

**US**

| State or city | People | PTO or vacation (forfeiture and payout) | Paid sick leave: law vs policy | FMLA and state job-protected leave | Paid family leave | Result |
| --- | --- | --- | --- | --- | --- | --- |

**Gaps found**

| # | Rule | Who it affects (people) | Policy fix | Owner |
| --- | --- | --- | --- | --- |

**Corrected policy wording**: the sections that change, in full.

**Assumptions** and **Check before you use it**.

Leave out the table for a country with no staff. Two pages at most, plus the corrected wording.

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `list_task_groups`, `create_note`, `create_task`,
`create_subtask` and `link_entities`. Tool names may carry a prefix. If
there is no such connector, skip this section silently and work exactly as
the rest of this skill says.

**When:** after step 14, once the check, its assumptions and the "Check
before you use it" list have been shown and the user has answered the offer
of other formats. If the check found no gaps, offer the note only. Skip it
for a run on the fictional Quellbrook example.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the leave entitlement check and for a task
   about the same work. If either exists, show it and offer to update or
   reuse it.
2. **Ask once, for both, before the first write,** in two or three lines:
   that you can save the leave entitlement check as a note and create one
   task with one subtask for each of the gaps found, linked to the note; the
   space and group (`list_spaces`, `list_task_groups`; suggest one, let the
   user pick); and who will be able to see the note. A new note is private
   to the user unless the tool is told otherwise: say so, and offer to share
   it with the space if teammates should read it. The user may take one part
   and drop the other. If they already answered the AgentTask question for
   this job earlier in this session, use that answer and don't ask again. If
   they say no, go on without AgentTask and don't ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the leave entitlement check as delivered, and the open
   questions or next steps; write "None" if there are none.
4. **Create the task** (`create_task`, then `create_subtask` for each of the
   gaps found, in the order and with the titles used in the leave
   entitlement check), with one sentence on the goal in its description, and
   link the note to it (`link_entities`). When reusing a task, add only the
   subtasks it lacks. If the note is private and the task is not, say so:
   teammates who open the task cannot read the note.
5. **Leave everything open.** Don't assign, start or close anything.
6. **Say what was saved, created and linked,** with codes or links.

Never put secrets, keys or private customer data in a note, task or comment.
This step changes nothing else in this skill: it comes after the skill's own
result and does not replace any file or message the skill asks for. If a
call to AgentTask fails, say so in one line and carry on.

## Try it

`examples/quellbrook-uk-leave-policy.md` is an HR adviser's summary of UK leave entitlements for the 2027 handbook, and `examples/quellbrook-us-leave-policy.md` is an HR generalist's PTO and leave summary for all US locations. Both come from Quellbrook Foods, a fictional 700-person food maker, and both have problems planted in them. When the user says "try it", "show me" or "use the example", ask whether they want the UK or the US example unless they've already said, then read that file, run the check job and list every problem before writing the corrected version. The answers are in `sample-data/answer-key.md` in the pack's GitHub repo (https://github.com/JordzPope/claude-skills-hr-compliance), outside this skill, so the user can check your work. Use the example's facts only for this; never carry them into a draft of the user's own case.

## Quality checks

- Every worker type and every state and city with staff has its own row and a result.
- UK: irregular-hours and part-year workers accrue at 12.07% of hours worked, and rolled-up holiday pay is used only for them, at 12.07%, itemised on the payslip.
- UK: holiday pay for the first 4 weeks includes regular overtime, commission and regularly paid premiums.
- UK: SSP is payable from the first day of sickness with no lower earnings limit, and every family leave shows its leave right and pay right separately, with paternity and unpaid parental leave as day-one rights.
- US: in every state and city with staff, the policy's paid sick leave meets or beats the law's amount and permitted uses.
- US: FMLA eligibility uses 12 months, 1,250 hours and 50 employees within 75 miles, and leaves nobody out by job title or part-time status; state paid family leave is shown for every state that has a program.
- US: forfeiture and payout of vacation or PTO on leaving follow each state's law.

## Guardrails

- The one rule for this pack: Claude drafts and checks the paperwork against the rules. A person confirms the law and makes every call about an employee. Here, Claude checks the policy against the rules; HR confirms the law, payroll sizes anything owed, and a person decides every individual leave request.
- Personal data: the check needs the policy and worker types only, and follows your organisation's AI policy. Absence and family leave records are personal data, and sickness and pregnancy details are health data, under UK GDPR and the Data Protection Act 2018; in the US, state privacy laws apply, such as the CCPA for California employees. Never paste passports, visas, National Insurance or Social Security numbers, medical information or bank details.
- Fairness: apply every rule the same way to every worker type. Treating part-time, irregular-hours or agency staff worse than full-timers, or attaching conditions to family leave, can breach the Part-time Workers Regulations and the Equality Act 2010 in the UK, and Title VII, the Pregnant Workers Fairness Act and the Equal Pay Act in the US. Never infer or mention protected characteristics.
- Law: UK: the Working Time Regulations 1998, the Employment Rights Act 1996 and the Employment Rights Act 2025 on legislation.gov.uk, and GOV.UK guidance on holiday, Statutory Sick Pay and family leave, with Acas; Northern Ireland has its own rules (nidirect). US: the Department of Labor's Wage and Hour Division for FMLA, the EEOC for the Pregnant Workers Fairness Act, and each state labor department, such as the California Labor Commissioner and Civil Rights Department, the New York State Department of Labor and the Illinois Department of Labor. Check the current version of every rule before you rely on it. This is a draft, never legal advice; take advice from employment counsel or a payroll specialist on anything contentious.
- No invented facts: entitlements, headcounts and pay elements come from the user or stay as placeholders.
