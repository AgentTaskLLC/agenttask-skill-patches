---
name: mandatory-training-matrix
description: Drafts or checks a mandatory training matrix showing who must be trained on what, why (the law or the risks of the role), how often, the deadline for new starters and the gaps in current records, for UK and US sites, covering health and safety by hazard, food hygiene, harassment prevention, data protection, OSHA training such as forklifts, and the US state harassment training rules. Use when an HR manager, HR adviser, L&D lead, compliance lead or health and safety manager asks for a compliance training matrix, a statutory or mandatory training plan, training requirements by role, which states require harassment training and how often, a forklift or OSHA training record check, a training gap analysis, or a check of an existing matrix or training records.
---

> Modified by AgentTask on 2026-12-31: an optional AgentTask step was added. See AGENTTASK-CHANGES.md.

# Mandatory Training Matrix

Produces the matrix that shows, for every role at every site, the training the law or the role's risks require, the legal basis, how often it's repeated, when new starters must have it, and the gaps in current records. Or checks a matrix and its records. It gives HR, L&D and site managers one list to work from and one place to see what's overdue.

**Data rule, before anything else:** never put real employees' names or identifying data into the chat: no names, employee or payroll numbers, National Insurance or Social Security numbers, passport, visa or share code details, tax references, dates of birth, home addresses, contact or bank details, and no health information. Replace people with made-up labels (A, B, C) and work from roles, counts, dates and document titles. If any of this appears in what the user shares, don't repeat it or work from it: say so plainly, ask them to remove it (start a new chat if their tool can't delete it), and carry on with labels.

## When to use

- "Build us a mandatory training matrix for the factory and head office."
- "Which of our states require harassment training, and how often?"
- "Check our training records. Who's overdue?"
- "Do the agency workers on the line need the same training as our own operatives?"
- "We've opened a warehouse in Ohio with forklifts. What training do we need?"

Wrong tool for designing a course or measuring whether training works; this skill sets who needs what, and by when. To tell staff about a new requirement, use Policy Change Notice.

## Inputs

Ask once for anything missing. Defaults in brackets.

1. **Essential: where your staff work:** UK (England, Scotland and Wales; say if Northern Ireland), US (federal plus the states where you have employees), or both. [no default; ask]
2. **Essential:** the roles at each site or in each state, with rough headcounts and the hazards or tasks involved: machinery, forklifts, chemicals, open food, driving, night or lone working, managing people. [taken from an attached org chart or existing matrix]
3. Current training records as a summary: course, role, how many are in date and the last completion dates. [no records shared; every row starts as "no record"]
4. People on site who aren't your employees: agency, temporary or contractors' staff. [agency workers at peak; who trains them is agreed with the agency]
5. Your own choices above the law: refresher cycles, extra courses, your certification or customer standard. [the legal minimum or the regulator's guidance, with your choices labelled]
6. Who owns training and where records are kept. [HR owns the matrix and records; site managers own health and safety training]

Never ask for names or health information, such as why someone can't do manual handling. Work with roles, counts and made-up references.

## Steps

Numbers in square brackets in these steps and the Quality checks are defaults. Use the user's own figure if they give one; otherwise use the default without asking.

1. Read what the user has given, including any attached matrix, records or org chart. If they've given a matrix or records, this is a check job: run the Quality checks on it, list every problem with where it sits (row, role, site) and why it matters, then write a corrected matrix and gap list.
2. Ask for missing essentials in one message, five questions at most, showing the defaults. If they say "just draft it", use the defaults and list the assumptions, but still ask where staff work, because it has no default.
3. Read `rules/uk.md` for UK staff, `rules/us.md` for US staff, or both if staff work in both countries, and then produce separate UK and US sections. Write each in that country's spelling and terms (UK: organisation, holiday, National Insurance number; US: organization, PTO or vacation, Social Security number). For US staff, apply federal rules, then each state's and city's rules, with remote staff under the state they work from.
4. List every role at every site: employees, with supervisors and managers on their own lines, new starters, agency or temporary workers, remote staff by state, and anyone who works alone or at night.
5. For each role, work out the training in four layers and label each row:
   - **Law (everyone):** required for everyone in that country or state, such as the site safety induction and fire training in the UK, or harassment training in the US states that mandate it.
   - **Law (task):** required because of a hazard or task: forklifts, chemicals, open food, machinery isolation, first aid, driving.
   - **Expected:** what a regulator's guidance expects so you can show you took reasonable steps, such as UK harassment prevention training under the all reasonable steps duty, or data protection training.
   - **Your choice:** courses and cycles you've chosen above the law.
6. For each training row, set the legal basis and source, who (roles, sites, states), frequency, new-starter deadline, who delivers it and where it's recorded. Use the frequency the law or regulator sets; where there's none, write "no fixed period in law" and propose a cycle labelled as your choice. Where states differ, give each state its own row, or apply the strictest rule to everyone and check it meets every state's timing.
7. Set new-starter deadlines from the task. Training for a hazardous task (forklifts, chemicals, machinery) comes before the person does it; hygiene instruction comes before anyone handles open food; the safety induction is on day one. Use the law's own deadline where it has one, such as California's six months for harassment training.
8. Compare records with the matrix. Mark each row in date, due within [60] days, overdue or no record, working from completion dates and the frequency (a three-year certificate issued in June 2023 ran out in June 2026). Count by role and site, and never list names.
9. Check training time. UK: health and safety training happens in working hours, and training time counts towards the minimum wage. US: required training is paid working time for non-exempt employees. Flag any mandatory training done unpaid or in the person's own time.
10. Cover people who aren't your employees. UK: the site gives agency workers the induction and the training for the job they do, agreed in writing with the agency. US: the host employer and the staffing agency share OSHA duties, and the host gives site-specific training. For independent contractors, keep to the safety induction and site rules (Worker Status Check in this pack explains why).
11. Write the gap list in priority order: overdue or missing training for a hazardous task first (a person decides whether that task pauses until the training is done), then legal mandates past their deadline, then expected training, then your choices.
12. Run the Quality checks and fix what fails.
13. Present the matrix, the coverage table and the gap list, then **Assumptions** and **Check before you use it**: headcounts by role and state, the hazards at each site, record dates, and which cycles are your own choice.
14. Offer a .docx or a CSV for your training system, a Policy Change Notice to tell staff about a new requirement, or the Handbook Policy Review if a policy promises training the matrix doesn't have.

## Output format

**Mandatory training matrix: [organisation], [country, sites and states]** · Records as at [date] · Owner: [role]

One part per country when staff work in both, UK first, each in its own spelling.

1. **Matrix**
   | # | Training | Layer: law (everyone), law (task), expected, your choice | Legal basis and source | Who: roles, sites, states | Frequency | New-starter deadline | Delivered by | Record kept in |
2. **Coverage by role**
   | Role and site | Headcount | [training 1] | [training 2] | [and so on] |
   Mark each cell R (required by law), E (expected), C (your choice) or leave it blank.
3. **Gaps from current records**
   | Priority | Training | Role and site | Status: overdue, due within [60] days, no record | Count | Action | Owner (proposed) | By |
4. **Notes:** training time and pay; agency workers and contractors; state differences. Under 150 words.
5. **Assumptions** and **Check before you use it**

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `list_task_groups`, `create_note`, `create_task`,
`create_subtask` and `link_entities`. Tool names may carry a prefix. If
there is no such connector, skip this section silently and work exactly as
the rest of this skill says.

**When:** after step 14, once the matrix, the coverage table and the gap
list have been shown and the user has answered the offer of other formats.
If no training records were shared, every row reads "no record", so offer
the note only. Skip it for a run on the fictional Quellbrook example.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the training matrix with its gap list and for a
   task about the same work. If either exists, show it and offer to update
   or reuse it.
2. **Ask once, for both, before the first write,** in two or three lines:
   that you can save the training matrix with its gap list as a note and
   create one task with one subtask for each of the hazardous-task and
   legally required training gaps, linked to the note; the space and group
   (`list_spaces`, `list_task_groups`; suggest one, let the user pick); and
   who will be able to see the note. A new note is private to the user
   unless the tool is told otherwise: say so, and offer to share it with the
   space if teammates should read it. The user may take one part and drop
   the other. If they already answered the AgentTask question for this job
   earlier in this session, use that answer and don't ask again. If they say
   no, go on without AgentTask and don't ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the training matrix with its gap list as delivered,
   and the open questions or next steps; write "None" if there are none.
4. **Create the task** (`create_task`, then `create_subtask` for each of the
   hazardous-task and legally required training gaps, in the order and with
   the titles used in the training matrix with its gap list), with one
   sentence on the goal in its description, and link the note to it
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

`examples/quellbrook-uk-training-matrix.md` and `examples/quellbrook-us-training-matrix.md` are training matrices with records summaries from Quellbrook Foods, a fictional 700-person food maker with a factory and head office in Leicester, a distribution centre in Columbus, Ohio, a Chicago office and remote sales staff in five US states. Each has problems planted in it. When the user says "try it", "show me" or "use the example", ask whether they want the UK or the US example unless they've already said, then read that file, run the check job on it and list every problem you find before writing the corrected version. The answers are in `sample-data/answer-key.md` in the pack's GitHub repo (https://github.com/JordzPope/claude-skills-hr-compliance), outside this skill, so the user can check your work. Use the example's facts only for this; never carry them into a draft of the user's own case.

## Quality checks

- Every role at every site appears, including supervisors, new starters, agency or temporary workers and remote staff under the state they work from.
- Every training row has a layer label, and every row labelled law names its legal basis and source.
- Every frequency and new-starter deadline matches the rules file for that country and state; where states differ, each state has its own row, or the strictest rule is applied and meets every state's timing.
- Every hazard or task the user named has matching training for every role exposed to it, due before the person starts that task.
- Every record older than its frequency allows is listed as overdue and every role with no record is listed as no record, by count, never by name.
- Mandatory training takes place in paid working time.

## Guardrails

- The one rule for this pack: Claude drafts and checks the paperwork against the rules. A person confirms the law and makes every call about an employee. This matrix sets out the training the rules require. A person confirms the law for each site and decides who may do a task, including whether someone whose training has lapsed stops that task until it's renewed.
- Personal data: keep records by role, count or made-up reference. Training records are personal data, covered by UK GDPR and the Data Protection Act 2018 for UK staff and by state privacy laws such as the CCPA for California employees. Follow your organisation's AI policy, and never paste passports, visas, National Insurance or Social Security numbers, medical information or bank details.
- Fairness: offer the same training on the same terms to everyone in a role: part-time, night-shift, agency and remote staff, and people back from leave. Adjust how training is delivered for disabled staff (Equality Act 2010 in the UK; the ADA in the US), and give it in a language and format people understand. Never use training data to infer anything about protected characteristics (Title VII in the US).
- Law: UK sources are the HSE (the Health and Safety at Work etc. Act 1974, the Management of Health and Safety at Work Regulations 1999 and L117 for lift trucks), the Food Standards Agency, the EHRC, the ICO and legislation.gov.uk; Northern Ireland has HSENI. US sources are OSHA, the DOL Wage and Hour Division for training time, and each state's civil rights agency or department of labor for harassment training. Check the current version. This is a draft and never legal advice; take advice from employment counsel, or your health and safety adviser, on anything contentious.
- No invented facts: headcounts, hazards, completion dates and providers come from the user or stay as placeholders, and every cycle that's your own choice is labelled.
