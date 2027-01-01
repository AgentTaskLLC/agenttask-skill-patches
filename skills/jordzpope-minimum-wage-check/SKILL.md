---
name: minimum-wage-check
description: Drafts or checks a minimum wage check for UK or US staff that tests each worker's effective hourly pay against the right legal minimum (UK National Living Wage and National Minimum Wage age bands and the apprentice rate; US federal, state and city minimum wages) after deductions, salary sacrifice and unpaid working time such as changing and hygiene checks, security checks, handovers, huddles, training and travel between sites, with the arithmetic shown and missed pay rises flagged. Use when someone asks to check pay against the minimum wage, run a National Minimum Wage or National Living Wage check, test pay after the April uprating or a state or city increase, check whether uniform, boots or equipment deductions or salary sacrifice take pay below the minimum, or check payroll's minimum wage workings.
---

> Modified by AgentTask on 2026-12-31: an optional AgentTask step was added. See AGENTTASK-CHANGES.md.

# Minimum Wage Check

Tests each worker's pay against the legal minimum that applies to them, after deductions and with unpaid working time counted, and shows every sum so payroll can follow it. Or checks a minimum wage check payroll has already done. It finds underpayments before a worker, the Fair Work Agency or the Department of Labor does.

**Data rule, before anything else:** never put real employees' names or identifying data into the chat: no names, employee or payroll numbers, National Insurance or Social Security numbers, passport, visa or share code details, tax references, dates of birth, home addresses, contact or bank details, and no health information. Replace people with made-up labels (A, B, C) and work from roles, counts, dates and document titles. If any of this appears in what the user shares, don't repeat it or work from it: say so plainly, ask them to remove it (start a new chat if their tool can't delete it), and carry on with labels.

## When to use

- "The National Living Wage went up in April. Can you check the factory still clears it?"
- "Payroll says everyone's above the minimum. Can you check their workings?"
- "We charge new starters for their uniform. Is that allowed?"
- "Our remote staff are in five states. Is anyone below the state or city minimum?"
- "Can salary sacrifice for pensions take someone below the minimum wage?"

Wrong tool for overtime, exempt status or the 48-hour limit (use the Working Hours Review) or for holiday pay (use the Leave Entitlement Check).

## Inputs

Ask once for anything missing. Defaults in brackets.

1. **Essential: where your staff work**: UK (England, Scotland and Wales; say if Northern Ireland), US (federal plus the states where you have employees), or both. [no default; ask]
2. **Essential:** anonymised pay data for one pay period, by role or made-up reference: pay rate, hours paid, gross pay, and every deduction or salary sacrifice. UK: each worker's age at the start of the period, and whether they're an apprentice and in which year. US: the state and city each person works in, and whether they're exempt or non-exempt. [no default; the check runs on this]
3. The period to test. UK: one pay reference period (a week or a month). US: one workweek. [the most recent complete period]
4. Time workers must spend at work or on work that isn't paid: changing into protective or hygiene clothing, hygiene or security checks, handovers, briefings or huddles, training, travel between sites or customers, waiting for a shift to start. [none known; listed for payroll and the site manager to confirm]
5. Pay changes due: the UK uprating on 1 April, state increases on 1 January or mid-year, city increases, and birthdays moving a UK worker into a higher age band. [the ones in the rules file that fall in or before the period]

Never ask for names, dates of birth, National Insurance or Social Security numbers, bank details or tax codes. An age in years is enough. If the user pastes names, switch to role or made-up reference and say so.

## Steps

1. Read what the user has given, including attachments. If they've given an existing minimum wage check or payroll's workings, this is a check job: run the Quality checks on it, list every problem with the row where it sits and why it matters, then write a corrected check.
2. Ask for missing essentials once, in one message, five questions at most, with the defaults shown. If the user says "just draft it", proceed on the defaults and list them as assumptions.
3. Read `rules/uk.md` for UK staff and `rules/us.md` for US staff. If staff are in both countries, read both and produce separate UK and US sections. Write each section in that country's spelling and terms (UK: organisation, holiday, National Insurance number, pay reference period; US: organization, PTO or vacation, Social Security number, workweek).
4. Set the minimum for every row before doing any sums, and note its effective date.
   - UK: use the worker's age at the start of the pay reference period. The apprentice rate applies only to apprentices under 19, or 19 and over in the first year of the apprenticeship; every other apprentice gets their age band rate. A period that starts on or after 1 April uses the new rates.
   - US: the minimum is the highest of the federal, state and city or county rates for the place the person works. A remote worker's rate follows where they actually work, usually home. Check each increase's effective date against the workweek.
5. Count the hours. Start from paid hours and add every block of unpaid time that counts as working time under the rules file, shown per shift and per period ("4 shifts × 15 minutes = 1 hour"). Leave out travel between home and the usual workplace, and meal breaks the worker is free to spend as they like. For UK salaried workers, use the hours actually worked when they run over the contract hours.
6. Count the pay.
   - UK: start from gross pay for the period. Count overtime and shift pay only at the basic rate, and take out tips, expense repayments and benefits in kind (except the accommodation offset). Then subtract deductions and payments for the employer's benefit or connected with the job (uniform, boots, tools, equipment, required training) and pay given up through salary sacrifice. Leave in deductions for the worker's own benefit, such as union subscriptions or pension contributions made outside salary sacrifice.
   - US: start from wages for the workweek, including commission and non-discretionary bonuses earned in it. Subtract deductions for items mainly for the employer's benefit (uniforms, tools, laptops or phones the job needs), because FLSA wages must be paid free and clear. Apply any stricter state rule on deductions and expense repayment from the rules file.
7. Divide pay counted by hours counted to get effective hourly pay, and compare it with the minimum. Work out any shortfall for the period as the minimum × hours counted, less pay counted. Show every sum in full, for example "(£490.00 − £10.00) ÷ 38 hours = £12.63 an hour; £12.71 × 38 = £482.98, so £2.98 short". Round only the final figures, to the penny or cent.
8. For each row that falls short, name the cause (wrong band or rate, a pay rise not applied, unpaid time, a deduction, salary sacrifice) and every other role or pay group that shares it, and say how far back it may go. UK: arrears are repaid at today's rate when that's higher. US: unpaid minimum wage can carry an equal amount in liquidated damages. Where unpaid time takes a US worker over 40 hours in the workweek, flag the unpaid overtime and pass it to the Working Hours Review. Leave the size of any back pay to payroll and advisers.
9. List the pay changes due in the next 12 months: rate upratings, state and city increases, and UK workers aged 17 or 20 who will move up a band (payroll supplies the month).
10. Run the Quality checks below and fix what fails before showing anything.
11. Present the check, then **Assumptions** and **Check before you use it**: each rate on the live source, each worker's age band or work location, the unpaid time payroll couldn't confirm, and whether any deduction was for the worker's own benefit.
12. Offer a .docx, a short note to payroll listing the fixes, or the Working Hours Review for overtime and exempt status.

## Output format

**Minimum wage check: [organisation or site], [pay reference period or workweek]**

**Rates used**: [rate], [age band or place], from [date] ([source]). One line each.

| Role or employee no. | Age band (UK) or work location (US) | Minimum | Hours counted (paid + unpaid working time) | Pay counted (gross − items that don't count) | Effective hourly pay | Result | Shortfall this period |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [role or number] | [band, or city and state] | [rate] | [37.5 + 0.5 = 38] | [£490.00 − £10.00 = £480.00] | [£12.63] | [Below] | [£2.98] |

**Problems found**: one numbered line per cause: what's wrong, the rows and pay groups it affects, the rule it breaks, the fix, and who acts (payroll, HR manager, site manager).

**Unpaid working time to confirm**: [activity], [minutes per shift], [roles].

**Pay changes due in the next 12 months**

| Date | Change | Who it affects | Action |
| --- | --- | --- | --- |

**Assumptions** and **Check before you use it**.

When staff are in both countries, repeat the table and lists under a UK heading and a US heading, each in that country's terms. Two pages at most.

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `list_task_groups`, `create_note`, `create_task`,
`create_subtask` and `link_entities`. Tool names may carry a prefix. If
there is no such connector, skip this section silently and work exactly as
the rest of this skill says.

**When:** once the check (or the corrected version, in a check job) has been
presented with the Assumptions and Check before you use it lists (step 11),
and after the follow-up offer in step 12. If no problems were found, offer
only the note. Skip it for the Try it example.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the minimum wage check and for a task about the
   same work. If either exists, show it and offer to update or reuse it.
2. **Ask once, for both, before the first write,** in two or three lines:
   that you can save the minimum wage check as a note and create one task
   with one subtask for each of the problems to fix, linked to the note; the
   space and group (`list_spaces`, `list_task_groups`; suggest one, let the
   user pick); and who will be able to see the note. A new note is private
   to the user unless the tool is told otherwise: say so. The user may take
   one part and drop the other. If they already answered the AgentTask
   question for this job earlier in this session, use that answer and don't
   ask again. If they say no, go on without AgentTask and don't ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the minimum wage check as delivered, and the open
   questions or next steps; write "None" if there are none.
4. **Create the task** (`create_task`, then `create_subtask` for each of the
   problems to fix, in the order and with the titles used in the minimum
   wage check), with one sentence on the goal in its description, and link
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

`examples/quellbrook-uk-pay-check.md` is payroll's minimum wage check for the Leicester factory, and `examples/quellbrook-us-pay-check.md` is the US payroll lead's check for the Columbus warehouse, the Chicago office and remote staff. Both come from Quellbrook Foods, a fictional 700-person food maker, and both have problems planted in them. When the user says "try it", "show me" or "use the example", ask whether they want the UK or the US example unless they've already said, then read that file, run the check job and list every problem before writing the corrected version. The answers are in `sample-data/answer-key.md` in the pack's GitHub repo (https://github.com/JordzPope/claude-skills-hr-compliance), outside this skill, so the user can check your work. Use the example's facts only for this; never carry them into a draft of the user's own case.

## Quality checks

- Every row has a minimum set from the worker's age band and apprenticeship year at the start of the period (UK) or the highest federal, state and local rate for where they work (US), with its effective date.
- Every block of unpaid working time in the data or the inputs is added to the hours counted, with the sum shown.
- Every deduction and salary sacrifice is classed as for the employer's benefit or connected with the job (taken off pay counted) or for the worker's own benefit (left in), with the reason.
- Every effective hourly rate and shortfall shows its sum, and every sum is correct to the penny or cent.
- Every row below the minimum names its cause and the other rows or pay groups that share it.
- Every rate rise or band change that fell in or before the period has been applied, or is flagged with the date it should have started.
- No names, dates of birth, National Insurance or Social Security numbers or bank details appear.

## Guardrails

- The one rule for this pack: Claude drafts and checks the paperwork against the rules. A person confirms the law and makes every call about an employee. Here, Claude does the sums and flags the rows; payroll and the HR manager confirm the rates on the live source, decide on back pay and speak to the people affected.
- Personal data: work with anonymised pay data, by role or made-up reference, and follow your organisation's AI policy. Pay records are personal data under UK GDPR and the Data Protection Act 2018; in the US, state privacy laws apply, such as the CCPA for California employees. Never paste passports, visas, National Insurance or Social Security numbers, medical information or bank details.
- Fairness: apply every rule the same way to everyone. When one row falls short, check everyone on the same rate, pattern or deduction. Age appears only as the band the minimum wage law sets; never infer or mention any other protected characteristic. Rates that clear the minimum can still breach equal pay law: the Equality Act 2010 in the UK, Title VII and the Equal Pay Act in the US.
- Law: UK: the National Minimum Wage Act 1998 and the National Minimum Wage Regulations 2015 on legislation.gov.uk, the rates and the "Calculating the minimum wage" guidance on GOV.UK, and HMRC and Fair Work Agency guidance. US: the Fair Labor Standards Act and the Department of Labor's Wage and Hour Division, each state labor department and any city labor standards office. Check the current version of every rate and rule before you rely on it. This is a draft, never legal advice; take advice from employment counsel or a payroll specialist on anything contentious, including back pay.
- No invented facts: rates come from the rules files or the live source; hours, pay and deductions come from the user or stay as placeholders.
