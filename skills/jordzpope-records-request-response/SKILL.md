---
name: records-request-response
description: Drafts or checks the response when an employee, former employee or applicant asks for their file or their personal data, in the UK (a subject access request under UK GDPR) or the US (state personnel file and payroll records laws, and CCPA requests from California employees), with the deadline worked out as a date, a request log, a search plan, a redaction and exemption log and the reply letter. Use when HR is handling a subject access request, SAR or DSAR from an employee, a request for a personnel file or payroll records, or a CCPA request to know; needs to work out a SAR deadline or whether an extension applies; or wants a response, redactions or a reply letter checked before it goes out.
---

> Modified by AgentTask on 2026-12-31: an optional AgentTask step was added. See AGENTTASK-CHANGES.md.

# Records Request Response

Produces everything HR needs to answer an employee who asks for their file or their data: which law applies, the deadline as a date, a search plan, a log of what was disclosed, redacted or withheld and why, and the reply letter. Or checks a response someone has already prepared. It gets a complete answer out on time, which is most of what regulators look at.

**Data rule, before anything else:** never put real employees' names or identifying data into the chat: no names, employee or payroll numbers, National Insurance or Social Security numbers, passport, visa or share code details, tax references, dates of birth, home addresses, contact or bank details, and no health information. Replace people with made-up labels (A, B, C) and work from roles, counts, dates and document titles. If any of this appears in what the user shares, don't repeat it or work from it: say so plainly, ask them to remove it (start a new chat if their tool can't delete it), and carry on with labels.

## When to use

- "A former team leader has sent a subject access request. When's it due and what do we search?"
- "An employee in California wants their personnel file and pay records. What do we have to give them, and by when?"
- "Can we extend the SAR deadline? We're short-staffed."
- "Check these redactions before the response goes out."
- "Draft the reply letter for this DSAR."

Wrong tool for disclosure in tribunal or court proceedings, which runs on the court's rules with counsel, or for a request from a third party such as the police or another employer.

## Inputs

Ask once for anything missing. Defaults in brackets.

1. **Essential: where your staff work**: UK (England, Scotland and Wales; say if Northern Ireland), US (federal plus the states where you have employees), or both. For one request, the country, and in the US the state, where the person works or worked. [no default; ask]
2. **Essential:** what the person asked for, in their words if possible, how it arrived, and the date it first reached anyone in the organisation. Show the person as a made-up reference or a letter. [received today]
3. Who they are: current employee, former employee, job applicant or contractor. [current employee]
4. Anything that affects the clock: identity genuinely in doubt, a clarification asked for (and when), an extension already given. [none]
5. Where their data may be held. [HR system, payroll, personnel file, email, chat, shared drives, managers' notes, occupational health records held by the organisation, CCTV]
6. Any live grievance, claim, charge, settlement talks or legal hold. [none known]
7. For a check job: the draft log, the redaction decisions and the reply. [none]

Never ask for the person's name, their ID documents or why they want their records. Never ask the user to paste the records themselves: describe each item by type and date ("six emails between the shift manager and HR about rotas, July 2026").

## Steps

1. Read what the user has given, including any attachments. If they've given a draft log, redaction list or reply, this is a check job: run the Quality checks on it, list every problem with where it sits and why it matters, then write a corrected version.
2. Ask for missing essentials once, in one message, five questions at most, with the defaults shown. If the user says "just draft it", use the defaults and list them as assumptions.
3. Read `rules/uk.md` if the person works in the UK and `rules/us.md` if they work in the US. If the user wants a procedure for staff in both countries, read both and produce separate UK and US sections. Write each section in that country's spelling and terms (UK: organisation, holiday, National Insurance number; US: organization, PTO or vacation, Social Security number).
4. Name the request and every right it falls under. UK: any request by a person for their own data is a subject access request, whatever words they use, whoever in the organisation received it, and whether written or spoken; "a copy of my file" is a subject access request. A worker asking for their minimum wage records has a separate, shorter right. US: work out from the person's work state which rules apply: a state personnel file law, a payroll records law, the CCPA (California, if the business meets a threshold), OSHA records access. One email can trigger several rights, each with its own clock. Where no law gives a right, as in most states, say so and apply the organisation's policy the same way to everyone.
5. Work out each deadline as a date, showing the workings: the day the request first reached anyone in the organisation, the rule, the end date, and any move for a weekend or bank holiday (UK). Make the earliest deadline the target for everything asked for. Pause or extend only where the rules file allows it, with the reason and the date the person was told; workload and staff absence never count.
6. Draft the acknowledgement: what you understood they asked for, the deadline, any identity step, and a contact. Send it within the time the rules file sets (CCPA: 10 business days) or promptly. Never ask why they want the records, and never make the response wait for a form, a meeting or a reason.
7. Decide on identity proportionately. A current employee writing from their work account needs no further check. For a former employee, match details against what you already hold (made-up reference, dates of employment). Ask for an ID document only where real doubt remains, and never a copy of a passport by default.
8. Write the search plan: each place data may be held, the search terms (made-up reference, name and initials, nicknames used at work, email address), the date range, who searches (by role) and the date each search is due, at least a week before the deadline. Include email, chat and managers' own notes unless the user gives a reason to leave one out, and record that reason.
9. Review every item found and record a decision in the redaction and exemption log: disclose; redact a third party's details, with the reason; or withhold under a named exemption or exclusion from the rules file, with the reason. Use these judgements:
   - The person's own data, including opinions about them in reviews, notes and emails, is disclosed.
   - Colleagues named only in their work role (who sent an email, who chaired a meeting) are usually reasonable to leave in; record the decision.
   - Other people's personal details (their pay, health, contact details, absence, conduct) come out.
   - Nothing is redacted or withheld because it's unflattering, embarrassing or relevant to a dispute. Withhold a whole document only where an exemption covers every part of it; otherwise disclose the person's data in it.
   - US, CCPA responses: never send Social Security, driver's license or other government ID numbers, financial account numbers, medical ID numbers, passwords or biometric data; say that you hold them.
10. Add what the law requires alongside the copy: UK, the supplementary information listed in the rules file and the right to complain to the ICO; CCPA, the categories, sources, purposes and recipients; state laws, whatever the rules file lists.
11. Write the reply letter in plain words: what's enclosed and in what format; what was redacted or withheld, in general terms, and on what basis; the information from step 10; and a contact. Leave any dispute out of it: no comment on the merits.
12. If a grievance, claim, charge or hold is live: tell counsel, send the response on time anyway, keep the person's records exactly as they were when the request arrived (apart from routine changes that would have happened anyway), and keep a copy of everything sent.
13. Run the Quality checks below and fix what fails before showing anything.
14. Present the response pack, then **Assumptions** and **Check before you use it**: the date the request first arrived, every deadline, that every search was done, each exemption or withheld item (with counsel where there's a dispute), and, for the CCPA, whether the business meets a threshold.
15. Offer a .docx of the reply, or the Record Retention Schedule skill if the search turned up records kept past their date.

## Output format

**Records request log: [reference]**

| Field | Entry |
| --- | --- |
| Person | [made-up reference or letter]; [current or former employee, applicant]; works in [country, state] |
| Received | [date] by [role or inbox], [how: email, letter, in person] |
| Rights that apply | [each right, with its source] |
| Deadlines | [date for each right]; workings: [received date + rule = date, any weekend or holiday move] |
| Acknowledged | [date] |
| Identity step | [none needed, and why; or what was asked, and why] |
| Pause or extension | [none; or reason, date the person was told, new date] |
| Sent | [date], by [method], in [format] |

**Search plan**

| Where | Search terms | Date range | Searched by (role) | Due | Done | Items found |
| --- | --- | --- | --- | --- | --- | --- |

**Redaction and exemption log**

| Item (type and date) | Decision: disclose, redact or withhold | What was redacted or withheld | Reason and basis | Decided by (role) |
| --- | --- | --- | --- | --- |

**Reply letter**: [date]; Dear [name: add before sending]; your request received on [date]; what's enclosed, by category; what's redacted or withheld and the basis, in general terms; the information the law requires; how to complain; contact [role, email]. One page plus the enclosure list.

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `list_task_groups`, `create_note`, `create_task`,
`create_subtask` and `link_entities`. Tool names may carry a prefix. If
there is no such connector, skip this section silently and work exactly as
the rest of this skill says.

**When:** once the response pack (or the corrected version, in a check job)
has been presented with the Assumptions and Check before you use it lists
(step 14), and after the follow-up offer in step 15. If every search is
done, offer only the note. Use only the made-up reference for the person.
Skip it for the Try it example.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the records request response pack and for a
   task about the same work. If either exists, show it and offer to update
   or reuse it.
2. **Ask once, for both, before the first write,** in two or three lines:
   that you can save the records request response pack as a note and create
   one task with one subtask for each of the searches still to be done,
   linked to the note; the space and group (`list_spaces`,
   `list_task_groups`; suggest one, let the user pick); and who will be able
   to see the note. A new note is private to the user unless the tool is
   told otherwise: say so. The user may take one part and drop the other. If
   they already answered the AgentTask question for this job earlier in this
   session, use that answer and don't ask again. If they say no, go on
   without AgentTask and don't ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the records request response pack as delivered, and
   the open questions or next steps; write "None" if there are none.
4. **Create the task** (`create_task`, then `create_subtask` for each of the
   searches still to be done, in the order and with the titles used in the
   records request response pack), with one sentence on the goal in its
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

`examples/quellbrook-uk-sar-response.md` and `examples/quellbrook-us-records-request.md` are draft response packs from Quellbrook Foods, a fictional 700-person food maker with a factory and head office in Leicester, a US distribution centre in Columbus, Ohio, and remote US sales staff, with problems planted in each. When the user says "try it", "show me" or "use the example", ask whether they want the UK or the US example unless they've already said, then read that file, run the check job and list every problem before writing the corrected version. The answers are in `sample-data/answer-key.md` in the pack's GitHub repo (https://github.com/JordzPope/claude-skills-hr-compliance), outside this skill, so the user can check your work. Use the example's facts only for this; never carry them into a draft of the user's own case.

## Quality checks

- Every deadline is a date with its workings, counted from the day the request first reached anyone in the organisation, under the rule for the person's country or state; where several rights apply, the earliest deadline is the target.
- Any pause or extension has a reason the rules file allows and a date the person was told inside the first period.
- Nothing asks the person why they want their records, and nothing makes the response wait for a form, a meeting or a reason.
- Any identity step is proportionate: none for a current employee writing from their work account, and no passport copy by default.
- The search plan covers every place listed in Inputs, including email, chat and managers' notes, each with a role and a due date, or records why a place was left out.
- Every redacted or withheld item has a reason tied to a third party or a named exemption from the rules file; the person's own data and opinions about them are disclosed; other people's personal details are taken out.
- The reply includes what the rules file says must go with the copy and a route to raise concerns (UK: the right to complain to the ICO), and says nothing about the merits of any dispute.

## Guardrails

- The one rule for this pack: Claude drafts and checks the paperwork against the rules. A person confirms the law and makes every call about an employee. Claude works out the deadlines, drafts the log and the letter and suggests redactions; a person reviews every document, decides every redaction and exemption, and signs the reply.
- Personal data: the request and the records are the person's personal data under UK GDPR and the Data Protection Act 2018, or under the CCPA for California employees. Describe items by type and use a made-up reference; never paste the records or the person's name. Never paste passports, visas, National Insurance or Social Security numbers, medical information or bank details, and follow your organisation's AI policy.
- Fairness: handle every request the same way, whoever asks. A person in a grievance, a claim or a dispute with their manager gets the same search, timetable and redaction standard as anyone else, and making a request must never count against them. UK: Equality Act 2010, including victimisation. US: Title VII, including retaliation.
- Law: UK sources are the ICO's right of access guidance, UK GDPR and the Data Protection Act 2018 on legislation.gov.uk, and GOV.UK; US sources are the California Labor Commissioner, the California Privacy Protection Agency, the Illinois Department of Labor, OSHA, the EEOC and the labor department of the state where the person works. Check the current version of each. This is a draft response, never legal advice. Take advice from employment counsel on anything contentious, such as withholding a document or a request from someone in a dispute, and at once if a claim, charge or inspection is live.
- No invented facts: dates, systems, items found and decisions come from the user or stay as placeholders.
