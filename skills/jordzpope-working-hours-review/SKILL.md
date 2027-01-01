---
name: working-hours-review
description: Drafts or checks a working hours review for UK or US staff, role by role. For the UK it covers the Working Time Regulations (the 48-hour average and written opt-outs, daily and weekly rest, rest breaks, night workers and young workers); for the US, exempt or non-exempt status by both the salary and duties tests, overtime over 40 hours in a workweek, the regular rate including shift differentials and non-discretionary bonuses, state daily overtime such as California's, and state meal and rest breaks. Use when someone asks to check rotas or shift patterns against the working time rules, review 48-hour opt-outs, check night worker or under-18 hours, check whether a role is correctly classed as exempt, audit overtime pay or the regular rate, or review breaks.
---

> Modified by AgentTask on 2026-12-31: an optional AgentTask step was added. See AGENTTASK-CHANGES.md.

# Working Hours Review

Checks each role's hours, breaks and overtime against the rules that apply, with the sums shown, and lists what has to change. Or checks a review someone has already done. The HR manager gets a role-by-role record of where the organisation stands on working time and overtime.

**Data rule, before anything else:** never put real employees' names or identifying data into the chat: no names, employee or payroll numbers, National Insurance or Social Security numbers, passport, visa or share code details, tax references, dates of birth, home addresses, contact or bank details, and no health information. Replace people with made-up labels (A, B, C) and work from roles, counts, dates and document titles. If any of this appears in what the user shares, don't repeat it or work from it: say so plainly, ask them to remove it (start a new chat if their tool can't delete it), and carry on with labels.

## When to use

- "We've moved the factory to 12-hour shifts. Can you check the rota against the Working Time Regulations?"
- "Do our supervisors need to sign a 48-hour opt-out?"
- "Are our shift leads properly exempt, or should they be getting overtime?"
- "Check that overtime is worked out on the right rate."
- "A 17-year-old starts on the line next month. What hours can they work?"

Wrong tool for testing pay against the minimum wage (use the Minimum Wage Check) or for holiday, sick and family leave (use the Leave Entitlement Check).

## Inputs

Ask once for anything missing. Defaults in brackets.

1. **Essential: where your staff work**: UK (England, Scotland and Wales; say if Northern Ireland), US (federal plus the states where you have employees), or both. [no default; ask]
2. **Essential:** each role or group with its work pattern: shift times, days a week, typical and highest weekly hours, and breaks (length, paid or unpaid, when taken). UK: whether anyone is under 18, works during the night or has signed an opt-out. US: exempt or non-exempt, salary, main duties, state of work, and how overtime is worked out. [no default]
3. Hours records for the period to test. UK: weekly hours over the reference period. US: hours per workday and workweek, with every kind of pay received. [UK: the last 17 weeks; US: one recent workweek with overtime]
4. Any agreement that changes the rules: a UK collective or workforce agreement on the reference period, night period or breaks; a California alternative workweek schedule adopted by secret-ballot election. [none]
5. Night work risk assessments (UK), and any minors on the payroll (both). [none]

Never ask for names, dates of birth or anything from a night worker's health assessment; "under 18" or "18 or over" is enough. If the user pastes names, switch to role or made-up reference and say so.

## Steps

1. Read what the user has given, including attachments. If they've given an existing working time review, overtime audit or exemption list, this is a check job: run the Quality checks on it, list every problem with the role where it sits and why it matters, then write a corrected review.
2. Ask for missing essentials once, in one message, five questions at most, with the defaults shown. If the user says "just draft it", proceed on the defaults and list them as assumptions.
3. Read `rules/uk.md` for UK staff and `rules/us.md` for US staff. If staff are in both countries, read both and produce separate UK and US sections. Write each section in that country's spelling and terms (UK: organisation, holiday, National Insurance number, rota; US: organization, PTO or vacation, Social Security number, workweek).
4. UK, role by role:
   - **48-hour average:** total hours in the reference period ÷ weeks, with the sum shown. Over 48 needs a signed, voluntary, written opt-out from each worker; check the opt-out lets them cancel. A role is outside the limit only if the worker decides their own working time; a rota'd role never is, whatever its title.
   - **Rest:** 11 hours between shifts, and 24 hours in every 7 days or 48 in every 14. Look at shift changes, call-outs and rest-day overtime. Where an exception applies, check compensatory rest is given.
   - **Breaks:** one uninterrupted 20-minute break away from the workstation when the working day runs over 6 hours. Two shorter breaks don't add up to it unless an agreement in input 4 says so.
   - **Night work:** treat as a night worker anyone who regularly works at least 3 hours in the night period (11pm to 6am unless agreed otherwise), whatever the shift is called. Check the night limit (an average of 8 hours in 24, sum shown), the 8-hour cap where the risk assessment finds special hazards or heavy strain, and that a free health assessment is offered before night work starts and regularly after.
   - **Under-18s:** 8 hours a day and 40 a week with no averaging and no opt-out, 30 minutes' break after 4.5 hours, 12 hours' daily rest, 48 hours' weekly rest and the night work ban in the rules file.
   - **Records:** enough to show the weekly and night limits are met, kept for two years.
5. US, role by role:
   - **Exempt status:** exempt only when the role passes both tests for a named exemption. Salary: at least $684 a week federally ($107,432 a year for highly compensated employees), and at least the state's own floor where it's higher, such as California's $70,304. Duties: the test in the rules file for that exemption, judged on what the person actually does. Job titles prove nothing. If either test fails, treat the role as non-exempt and flag the overtime it has missed for payroll and counsel.
   - **Overtime:** time and a half of the regular rate for hours over 40 in the workweek, counting all hours worked, including unpaid time flagged by the Minimum Wage Check.
   - **Regular rate:** all pay for the workweek, including shift differentials, non-discretionary bonuses and commission, ÷ total hours worked. The overtime premium is half the regular rate × overtime hours, on top of straight time for every hour. Show the sum and the shortfall for the workweek.
   - **State rules:** daily overtime and seventh-day rules (California: over 8 hours in a workday, double time over 12, unless a valid alternative workweek schedule exists; an individual's request isn't one), meal and rest breaks and their premiums, and state salary floors. Check every state where the role has people.
   - **Minors:** federal and state hours limits and banned tasks, such as driving a forklift under 18.
6. For each finding, give the rule, the role, how many people it covers, the sum where there is one, the fix (opt-out, rota change, extra break, health assessment, reclassification, recalculated overtime) and who acts. Mark any back pay for payroll and counsel to size.
7. Run the Quality checks below and fix what fails before showing anything.
8. Present the review, then **Assumptions** and **Check before you use it**: the hours records used, what each role actually does day to day, any agreement or election in place, and each rule on the live source.
9. Offer a .docx, a note to the site manager on rota changes, or the Minimum Wage Check for the same roles.

## Output format

**Working hours review: [organisation or site], [period]**

**UK roles**

| Role | People | Pattern | Average weekly hours (sum) | Opt-outs | Rest and breaks | Night or under-18 | Result |
| --- | --- | --- | --- | --- | --- | --- | --- |

**US roles**

| Role | People | State | Status claimed | Salary test | Duties test | Overtime and regular rate (sum) | State daily overtime and breaks | Result |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |

**Findings**

| # | Rule | Role and people | Sum | Fix | Owner |
| --- | --- | --- | --- | --- | --- |

**Assumptions** and **Check before you use it**.

Leave out the table for a country with no staff. Two pages at most.

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `list_task_groups`, `create_note`, `create_task`,
`create_subtask` and `link_entities`. Tool names may carry a prefix. If
there is no such connector, skip this section silently and work exactly as
the rest of this skill says.

**When:** once the review (or the corrected version, in a check job) has
been presented with the Assumptions and Check before you use it lists (step
8), and after the follow-up offer in step 9. If there are no findings, offer
only the note. Skip it for the Try it example.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the working hours review and for a task about
   the same work. If either exists, show it and offer to update or reuse it.
2. **Ask once, for both, before the first write,** in two or three lines:
   that you can save the working hours review as a note and create one task
   with one subtask for each of the findings to fix, linked to the note; the
   space and group (`list_spaces`, `list_task_groups`; suggest one, let the
   user pick); and who will be able to see the note. A new note is private
   to the user unless the tool is told otherwise: say so. The user may take
   one part and drop the other. If they already answered the AgentTask
   question for this job earlier in this session, use that answer and don't
   ask again. If they say no, go on without AgentTask and don't ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the working hours review as delivered, and the open
   questions or next steps; write "None" if there are none.
4. **Create the task** (`create_task`, then `create_subtask` for each of the
   findings to fix, in the order and with the titles used in the working
   hours review), with one sentence on the goal in its description, and link
   the note to it (`link_entities`). When reusing a task, add only the
   subtasks it lacks. If the note is private and the task is not, say so:
   teammates who open the task cannot read the note.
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

`examples/quellbrook-uk-hours-review.md` is an HR adviser's working time review for the Leicester factory and head office, and `examples/quellbrook-us-hours-review.md` is an HR generalist's wage and hour review for the Columbus warehouse, the Chicago office and remote staff. Both come from Quellbrook Foods, a fictional 700-person food maker, and both have problems planted in them. When the user says "try it", "show me" or "use the example", ask whether they want the UK or the US example unless they've already said, then read that file, run the check job and list every problem before writing the corrected version. The answers are in `sample-data/answer-key.md` in the pack's GitHub repo (https://github.com/JordzPope/claude-skills-hr-compliance), outside this skill, so the user can check your work. Use the example's facts only for this; never carry them into a draft of the user's own case.

## Quality checks

- Every role in the input appears in a table with a result, and every average, regular rate and overtime figure shows its sum, correctly worked.
- UK: every role averaging over 48 hours has a signed opt-out on file for each worker or is flagged, and no title-based exception is accepted for a rota'd role.
- UK: every role that regularly works 3 hours or more in the night period is treated as night work, with the night limit and health assessments checked.
- UK: every working day over 6 hours has one uninterrupted 20-minute break, and every under-18 is within 8 hours a day, 40 a week and a 30-minute break after 4.5 hours.
- US: every exempt role passes both the salary test (federal and the state's own floor) and the duties test for a named exemption, or is flagged as non-exempt.
- US: every overtime figure uses the regular rate with all non-excludable pay included, and state daily overtime is applied where it applies.
- No names, dates of birth or health assessment details appear.

## Guardrails

- The one rule for this pack: Claude drafts and checks the paperwork against the rules. A person confirms the law and makes every call about an employee. Here, Claude checks the patterns and does the sums; the HR manager confirms the law, and people decide on rota changes, reclassification and back pay, and talk to the staff affected.
- Personal data: work with roles, patterns and anonymised hours, and follow your organisation's AI policy. Hours and pay records are personal data under UK GDPR and the Data Protection Act 2018; in the US, state privacy laws apply, such as the CCPA for California employees. Night worker health assessments are health data: keep them out of the chat. Never paste passports, visas, National Insurance or Social Security numbers, medical information or bank details.
- Fairness: apply every rule the same way to every role and everyone in it. Rota changes can bear harder on some groups, such as people with caring responsibilities or a disability, so record the business reason and any adjustments. Never infer or mention protected characteristics. Pay for the same work must also meet the Equality Act 2010, including equal pay, in the UK, and Title VII and the Equal Pay Act in the US.
- Law: UK: the Working Time Regulations 1998 on legislation.gov.uk, GOV.UK guidance on maximum weekly hours, rest breaks and night working, HSE guidance on working time and young workers, and Acas; Northern Ireland has its own regulations. US: the Fair Labor Standards Act with 29 CFR Parts 541 and 778 from the Department of Labor's Wage and Hour Division, and each state labor department, such as the California Labor Commissioner. Check the current version of every rule before you rely on it. This is a draft, never legal advice; take advice from employment counsel or a payroll specialist on anything contentious, including reclassification and back pay.
- No invented facts: hours, duties, salaries and agreements come from the user or stay as placeholders.
