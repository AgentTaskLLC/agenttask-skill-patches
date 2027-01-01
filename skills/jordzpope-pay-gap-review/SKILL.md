---
name: pay-gap-review
description: Drafts or checks a pay gap review from aggregate pay figures for UK or US employers, with the reporting duties that apply, the actions, and small groups suppressed so no individual's pay can be seen. For the UK it covers gender pay gap reporting for employers with 250 or more employees (the six measures, the snapshot date, the deadline, the written statement) and the equality action plan expected from 2027; for the US, EEO-1 demographic reporting at 100 employees, state pay data reports where they apply such as California's, and a pay equity audit run through employment counsel to keep it privileged. Use when someone asks to calculate or check gender pay gap figures, write or check a gender pay gap report or narrative, plan an equality action plan, check whether pay data reporting applies, or summarise pay equity results for leadership or the board.
---

> Modified by AgentTask on 2026-12-31: an optional AgentTask step was added. See AGENTTASK-CHANGES.md.

# Pay Gap Review

Works out or checks pay gap figures from aggregate data, sets out the reporting duties that apply and their deadlines, and drafts the actions, without showing any one person's pay. Or checks a draft report someone has already written. The figures and the duties are right before they reach the board or a government portal.

**Data rule, before anything else:** never put real employees' names or identifying data into the chat: no names, employee or payroll numbers, National Insurance or Social Security numbers, passport, visa or share code details, tax references, dates of birth, home addresses, contact or bank details, and no health information. Replace people with made-up labels (A, B, C) and work from roles, counts, dates and document titles. If any of this appears in what the user shares, don't repeat it or work from it: say so plainly, ask them to remove it (start a new chat if their tool can't delete it), and carry on with labels.

## When to use

- "Can you check our gender pay gap figures before we upload them?"
- "Write the narrative for our gender pay gap report."
- "Do we have to file a California pay data report if only a few of our staff are there?"
- "Summarise our pay equity results for the board without showing anyone's salary."
- "What should go in our equality action plan?"

Wrong tool for setting or changing one person's pay, or deciding an equal pay complaint (people and counsel decide those), and for salary ranges in job adverts (use the Offer and Contract Check).

## Inputs

Ask once for anything missing. Defaults in brackets.

1. **Essential: where your staff work**: UK (England, Scotland and Wales; say if Northern Ireland), US (federal plus the states where you have employees), or both. [no default; ask]
2. **Essential:** aggregate pay figures, already grouped by payroll: for the UK, mean and median hourly pay and bonus pay for men and women, the number of men and women receiving a bonus, and the number of men and women in each pay quartile; for the US, headcount and median or mean pay by sex (and race or ethnicity if you analyse it) for each job group. [no default]
3. Who's counted, and the headcount on the snapshot date (UK) or in total and by state (US), including any agency workers, contractors or part-time staff left in or out. [ask]
4. The smallest group you'll report. [10 people: any group with fewer men or fewer women than this is suppressed]
5. The reporting year. [UK: snapshot date 5 April 2026 (private and voluntary sector); US: the current EEO-1 and state reporting cycle]
6. Actions already agreed, with owners. [none]

Work only with aggregate figures. Never ask for names, made-up references, individual salaries, or any person's sex, ethnicity, disability or other characteristic. If the user pastes pay for individual people, don't repeat it or work from it: ask payroll for the grouped figures instead and say why.

## Steps

1. Read what the user has given, including attachments. If they've given a draft gender pay gap report, pay equity summary or board paper, this is a check job: run the Quality checks on it, list every problem with the section where it sits and why it matters, then write a corrected version.
2. Ask for missing essentials once, in one message, five questions at most, with the defaults shown. If the user says "just draft it", proceed on the defaults and list them as assumptions.
3. Read `rules/uk.md` for UK staff and `rules/us.md` for US staff. If staff are in both countries, read both and produce separate UK and US sections. Write each section in that country's spelling and terms (UK: organisation, holiday, National Insurance number, gender pay gap; US: organization, PTO or vacation, Social Security number, pay equity).
4. Set out which duties apply, each with its count, deadline, where it's filed and its source.
   - UK: gender pay gap reporting applies at 250 or more relevant employees on the snapshot date. Agency workers count for their agency, never the hirer. Note the equality action plan expected from 2027, and say that Northern Ireland differs.
   - US: EEO-1 Component 1 at 100 employees, while it stands (the EEOC proposed rescinding it in July 2026; check eeoc.gov); state pay data reports by each state's own test (California counts employees everywhere, with at least one in California); Illinois' equal pay registration; and that federal law asks private employers for no pay gap figure.
5. Check the inputs add up: group sizes match the headcount, quartile counts match the full-pay relevant employees, and the pay definitions match the rules file (UK: hourly pay from full-pay relevant employees; bonus measures from all relevant employees).
6. Calculate or recalculate every figure, showing the sum. UK gaps use men's pay as the denominator: (men's figure − women's figure) ÷ men's figure × 100, to one decimal place, for the mean and median hourly pay and the mean and median bonus pay. Add the proportion of men and of women receiving a bonus, and the proportion of men and of women in each quartile. A negative gap means women's figure is higher; report it as negative. For US summaries, state each ratio as women's figure ÷ men's figure and the gap as 100% minus that.
7. Suppress small groups. Any breakdown (team, site, grade, state) with fewer men or fewer women than the minimum in input 4 is replaced by "fewer than [minimum]; folded into [larger group]". Then check that no two published figures can be subtracted to reveal a suppressed group or one person's pay.
8. Explain what drives the gap in plain words, from the data only: the quartile mix, which roles men and women hold, bonus eligibility, part-time work, shift premiums. Never speculate about individuals or about reasons the data doesn't show.
9. Draft actions, each with an owner role, a date and a measure. UK: shape them so they can feed the equality action plan. US: recommend that any analysis below the aggregate (individual comparisons, regression, adjustments) is commissioned by employment counsel so it's privileged, kept to the people who need it, and that people decide any pay changes.
10. Run the Quality checks below and fix what fails before showing anything.
11. Present the review, then **Assumptions** and **Check before you use it**: the headcount and who was counted, payroll's grouped figures, the signatory, each deadline and rule on the live source.
12. Offer a .docx, a one-page board summary, or the Compliance Calendar to diarise the deadlines.

## Output format

**Pay gap review: [organisation], [reporting year]**

**Duties that apply**

| Duty | Applies? | Why (the count) | Deadline | Where it's filed | Source |
| --- | --- | --- | --- | --- | --- |

**UK figures** (snapshot date [date]; [n] relevant employees, [n] full-pay relevant employees)

| Measure | Men | Women | Gap and sum |
| --- | --- | --- | --- |

Six measures: mean and median hourly pay gap, mean and median bonus gap, the proportion of men and of women receiving a bonus, and the proportion of men and of women in each of the four quartiles.

**US figures** (data date [date])

| Job group | Men | Women | Men's figure | Women's figure | Women's as % of men's (sum) |
| --- | --- | --- | --- | --- | --- |

**What drives the gap**: three to five points from the data.

**Actions**

| Action | Owner | Date | Measure |
| --- | --- | --- | --- |

**Suppressed breakdowns**: each one withheld, and why.

**Assumptions** and **Check before you use it**.

Leave out the figures for a country with no staff. Two pages at most.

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
11), and after the follow-up offer in step 12. Leave out any US analysis
below the aggregate that belongs with employment counsel. Skip it for the
Try it example.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the pay gap review and for a task about the
   same work. If either exists, show it and offer to update or reuse it.
2. **Ask once, for both, before the first write,** in two or three lines:
   that you can save the pay gap review as a note and create one task with
   one subtask for each of the pay gap actions, linked to the note; the
   space and group (`list_spaces`, `list_task_groups`; suggest one, let the
   user pick); and who will be able to see the note. A new note is private
   to the user unless the tool is told otherwise: say so. The user may take
   one part and drop the other. If they already answered the AgentTask
   question for this job earlier in this session, use that answer and don't
   ask again. If they say no, go on without AgentTask and don't ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the pay gap review as delivered, and the open
   questions or next steps; write "None" if there are none.
4. **Create the task** (`create_task`, then `create_subtask` for each of the
   pay gap actions, in the order and with the titles used in the pay gap
   review), with one sentence on the goal in its description, and link the
   note to it (`link_entities`). When reusing a task, add only the subtasks
   it lacks. If the note is private and the task is not, say so: teammates
   who open the task cannot read the note.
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

`examples/quellbrook-uk-gender-pay-gap-draft.md` is the UK HR manager's draft 2026 gender pay gap report, and `examples/quellbrook-us-pay-equity-summary.md` is the US HR generalist's pay equity summary for the leadership team. Both come from Quellbrook Foods, a fictional 700-person food maker, and both have problems planted in them. When the user says "try it", "show me" or "use the example", ask whether they want the UK or the US example unless they've already said, then read that file, run the check job and list every problem before writing the corrected version. The answers are in `sample-data/answer-key.md` in the pack's GitHub repo (https://github.com/JordzPope/claude-skills-hr-compliance), outside this skill, so the user can check your work. Use the example's facts only for this; never carry them into a draft of the user's own case.

## Quality checks

- Every duty that applies is listed with its headcount test, deadline, filing place and source, and every duty that doesn't apply says why, using the correct count.
- Every gap figure shows its sum, uses men's pay as the denominator, and is correct to one decimal place.
- A UK report includes all six measures, counts relevant employees only (agency workers out), and takes hourly pay and quartiles from full-pay relevant employees.
- No group with fewer men or fewer women than the minimum group size appears, and no combination of published figures reveals a suppressed group or one person's pay.
- Every action has an owner role, a date and a measure.
- US: any analysis below the aggregate is marked to be commissioned through employment counsel before it's run or shared, and its circulation is limited.
- No names, made-up references or individual salaries appear.

## Guardrails

- The one rule for this pack: Claude drafts and checks the paperwork against the rules. A person confirms the law and makes every call about an employee. Here, Claude checks the figures and drafts the report; a person confirms the law, a director signs the statement, and people decide any pay change, with counsel where the analysis is privileged.
- Personal data: aggregate figures only, and follow your organisation's AI policy. Pay is personal data, and sex, ethnicity and disability figures can identify people in small groups, under UK GDPR and the Data Protection Act 2018; in the US, state privacy laws apply, such as the CCPA for California employees. Never paste passports, visas, National Insurance or Social Security numbers, medical information or bank details.
- Fairness: apply the same definitions and the same suppression rule to every group. Explain gaps from the data, never from assumptions about men or women. Equal pay is a legal duty on its own: the Equality Act 2010 in the UK; Title VII and the Equal Pay Act in the US, with stricter state laws.
- Law: UK: the Equality Act 2010 (Gender Pay Gap Information) Regulations 2017 and the Employment Rights Act 2025 on legislation.gov.uk, GOV.UK gender pay gap and equality action plan guidance, and the EHRC's Code of Practice on equal pay; Northern Ireland has its own rules (Equality Commission for Northern Ireland). US: the EEOC for EEO-1, Title VII and the Equal Pay Act, the California Civil Rights Department for pay data reporting, the Illinois Department of Labor, and each state labor department. Check the current version of every rule and deadline before you rely on it. This is a draft, never legal advice; take advice from employment counsel or a payroll specialist on anything contentious.
- No invented facts: figures, headcounts and actions come from the user or stay as placeholders.
