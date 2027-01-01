---
name: record-retention-schedule
description: Drafts or checks an HR record retention schedule for staff in the UK, the US or both, setting each record type (recruitment, contracts, pay, time, leave, right to work or Form I-9, health and safety, training, disciplinary, leaver files) against its legal minimum and source, the organisation's chosen period and the reason, where it is held, who owns it and how it is deleted, with a section on legal holds. Use when an HR manager, HR adviser or people operations lead asks for a retention schedule or a data retention policy for employee records, how long to keep personnel files, payroll, timesheets, right to work checks or I-9s, when to delete leaver files or candidate CVs, or to check an existing retention schedule.
---

> Modified by AgentTask on 2026-12-31: an optional AgentTask step was added. See AGENTTASK-CHANGES.md.

# Record Retention Schedule

Produces the schedule that tells everyone what to keep, for how long, where, and when and how to delete it: one row per type of employee record, with the legal minimum and its source beside the period you choose. Or checks a schedule you already have. It swaps "keep everything just in case" for periods you can defend to a regulator, an inspector or a tribunal.

**Data rule, before anything else:** never put real employees' names or identifying data into the chat: no names, employee or payroll numbers, National Insurance or Social Security numbers, passport, visa or share code details, tax references, dates of birth, home addresses, contact or bank details, and no health information. Replace people with made-up labels (A, B, C) and work from roles, counts, dates and document titles. If any of this appears in what the user shares, don't repeat it or work from it: say so plainly, ask them to remove it (start a new chat if their tool can't delete it), and carry on with labels.

## When to use

- "How long do we have to keep personnel files after someone leaves?"
- "Write a retention schedule for our HR records, covering the UK factory and the US warehouse."
- "Check our data retention policy before the privacy notice goes out."
- "Can we delete candidate CVs after six months? What about timesheets and I-9s?"
- "We've never deleted anything. Where do we start?"

Wrong tool for answering one employee's request for their records (use Records Request Response) or for deciding what to keep in a live dispute, which is for counsel.

## Inputs

Ask once for anything missing. Defaults in brackets.

1. **Essential: where your staff work**: UK (England, Scotland and Wales; say if Northern Ireland), US (federal plus the states where you have employees), or both. [no default; ask]
2. **Essential:** the record types to cover, or your current schedule. [the ten standard types: recruitment, contracts, pay, time, leave, right to work or Form I-9, health and safety, training, disciplinary, leaver files]
3. Where each type is held: HR system, payroll, applicant tracking system, shared drive, paper. [a placeholder on each row]
4. Who owns each type, by role. [HR owns personnel and recruitment records; the payroll lead owns pay and time records; the health and safety lead owns safety records]
5. How you choose a period where the law sets none, or sets a short one. [the legal minimum, or the main claim period plus one year where that's longer; nothing kept indefinitely]
6. Anything that changes the periods: hazardous substances or health surveillance, fingerprint or face-scan time clocks, government contracts, union agreements, insurer requirements. [none]
7. Any live claim, charge, inspection, records request or legal hold. [none]

Never ask for any employee's details. A retention schedule covers types of record, so it needs no names, numbers or cases.

## Steps

1. Read what the user has given, including any attached policy or schedule. If they've given an existing schedule, this is a check job: run the Quality checks on it, list every problem with the row it sits in and why it matters, then write a corrected schedule.
2. Ask for missing essentials once, in one message, five questions at most, with the defaults shown. If the user says "just draft it", use the defaults and list them as assumptions.
3. Read `rules/uk.md` for staff in the UK and `rules/us.md` for staff in the US. If staff work in both, read both and produce separate UK and US sections. Write each section in that country's spelling and terms (UK: organisation, holiday, National Insurance number; US: organization, PTO or vacation, Social Security number).
4. Split record types where the law splits them, because one period for a whole folder is usually wrong for part of it. Pay records and time records have different minimums. Right to work copies or Forms I-9 sit apart from the personnel file, on their own clock. Medical, occupational health and health surveillance records sit apart with restricted access. Unsuccessful candidates' records are separate from the hired person's, whose recruitment record moves to the personnel file.
5. For each record type, take the legal minimum from the rules file with its source and the event that starts the clock: the end of the tax year, the end of employment, the date of hire, the date of the record, the end of the calendar year. Where two rules cover the same record (two UK regulations, or federal and state law), use the longer one and name both. Time records often do double duty: in the UK they also prove minimum wage was paid, and in the US a state may set a longer period than the FLSA. Where the law sets no minimum, write "none set by law" and name the guidance that applies.
6. Set the organisation's period for each row, using the user's approach from Inputs. Every period is at least the legal minimum. Where it's longer, give the reason in one line: the claim period it covers (from the rules file), a contract, an insurer, a union agreement. Give every row a number and a trigger. Where the law sets a long period, such as 40 years for some health surveillance records, write the number. Check for legal maximums too: UK right to work copies are destroyed after the employment plus two years, and Illinois sets a destruction deadline for biometric data.
7. For records with two clocks, write the rule in words and add a worked example: "Form I-9: the later of three years after the hire date or one year after employment ends. Hired 1 March 2020, left 30 June 2026: delete after 30 June 2027."
8. Fill in where each type is held, the owner by role, and the deletion step: who deletes, how (secure shredding, a purge in the system, and copies in email, shared drives and backups where possible) and how often the deletion review runs, quarterly unless the user says otherwise. Add a deletion log: record type, date range deleted, method, done by (role), date. The log holds no personal data.
9. Write the legal hold section: what starts a hold (a claim or charge, an inspection, a records request, a grievance likely to lead to a claim, a solicitor's or attorney's letter, any litigation you can reasonably expect), who issues it and who lifts it, in writing; that it stops deletion of every record it covers, including email, chat and time-clock data; and that it overrides every date in the schedule. If the user mentions a live matter, say which rows it touches and that their deletion steps are paused.
10. Add a line on statistics: anonymised data, such as headcount trends or pay gap figures, can be kept once no one can be identified from it.
11. Run the Quality checks below and fix what fails before showing anything.
12. Present the schedule, then **Assumptions** and **Check before you use it**: each legal minimum against the live source, the rules for every US state where you have staff, whether your systems can actually delete on the date, union agreements and insurer requirements, and whether any hold is live.
13. Offer a .docx, the Employee Privacy Notice skill (which tells staff these periods) or Records Request Response.

## Output format

**Record retention schedule: [organisation], [UK or US] staff**

Owner of this schedule: [role]. Approved by: [role], [date]. Next review: [date; at least yearly and after any law change].

| Record type | What it includes | Legal minimum and source | Clock starts | Our period | Why this period | Where held | Owner (role) | Deletion step |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [type] | [documents and data] | [period; source] or none set by law | [trigger event] | [number and trigger] | [legal minimum, or the reason in one line] | [system or location] | [role] | [method, by whom, how often] |

**Legal holds**: what starts a hold, who issues and lifts it, how record owners are told, and that a hold overrides every period above.

**Deletion review and log**: how often, who runs it, and the log's fields.

**Anonymised data**: what's kept for statistics, and in what form.

With staff in both countries, give the UK schedule and the US schedule as separate sections, each in its own spelling and terms. One to two pages per country.

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `create_note` and `update_note`. Tool names may carry a
prefix. If there is no such connector, skip this section silently and work
exactly as the rest of this skill says.

**When:** after step 13, once the schedule, its assumptions and the "Check
before you use it" list have been shown and the user has answered the offer
of other formats. Leave details of any live claim or legal hold out of the
note. Skip it for a run on the fictional Quellbrook example.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the record retention schedule. If there is one,
   offer to update it (`update_note`) instead of making a second one.
2. **Ask once, before the first write,** in two or three lines: that you can
   save the record retention schedule as a note, its title, the space
   (`list_spaces`; suggest one, let the user pick), and who will be able to
   see it. A new note is private to the user unless the tool is told
   otherwise: say so, and offer to share it with the space if teammates
   should read it. If the user already answered the AgentTask question for
   this job earlier in this session, use that answer and don't ask again. If
   they say no, go on without AgentTask and don't ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the record retention schedule as delivered, and the
   open questions or next steps; write "None" if there are none.
4. **Say what was saved,** with its link.

Never put secrets, keys or private customer data in a note, task or comment.
This step changes nothing else in this skill: it comes after the skill's own
result and does not replace any file or message the skill asks for. If a
call to AgentTask fails, say so in one line and carry on.

## Try it

`examples/quellbrook-uk-retention-schedule.md` and `examples/quellbrook-us-retention-schedule.md` are draft schedules from Quellbrook Foods, a fictional 700-person food maker with a factory and head office in Leicester and a US distribution centre in Columbus, Ohio, with problems planted in each. When the user says "try it", "show me" or "use the example", ask whether they want the UK or the US example unless they've already said, then read that file, run the check job and list every problem before writing the corrected version. The answers are in `sample-data/answer-key.md` in the pack's GitHub repo (https://github.com/JordzPope/claude-skills-hr-compliance), outside this skill, so the user can check your work. Use the example's facts only for this; never carry them into a draft of the user's own case.

## Quality checks

- Every row has a legal minimum with its source and the event that starts the clock, or says "none set by law" and names the guidance that applies.
- No period is shorter than the legal minimum, and where two rules cover the same record, the longer one is used.
- No row says "forever", "indefinitely", "permanently" or "until no longer needed": every period has a number and a trigger.
- Every period longer than the legal minimum, and every record type with no legal minimum, has a reason in one line.
- Every row names where the record is held, an owner by role and a deletion step with a method.
- Right to work copies or Forms I-9, and medical or health records, have rows of their own, apart from the general personnel file.
- The legal hold section says what starts a hold, who issues and lifts it, and that it overrides every period, and any live matter the user mentions has its rows paused.

## Guardrails

- The one rule for this pack: Claude drafts and checks the paperwork against the rules. A person confirms the law and makes every call about an employee. Claude proposes periods and reasons; the HR lead confirms each legal minimum against the live source and approves the schedule, and nobody deletes a record under a hold.
- Personal data: the schedule is how you meet storage limitation under UK GDPR and the Data Protection Act 2018, and, for California employees, the CCPA's rule against keeping data longer than reasonably necessary. It needs no personal data. Never paste passports, visas, National Insurance or Social Security numbers, medical information or bank details, and follow your organisation's AI policy.
- Fairness: apply each period the same way to everyone in a record type, whatever their site, shift or role. The one exception is a legal hold, which keeps the records a claim or request needs, whoever it involves. UK: Equality Act 2010. US: Title VII.
- Law: UK sources are the Home Office, HMRC, GOV.UK, legislation.gov.uk, HSE and the ICO; US sources are USCIS, the DOL, the EEOC, the IRS, OSHA and the labor department of each state where you have staff. Check the current version of each before you rely on it. This is a draft schedule, never legal advice. Take advice from employment counsel on anything contentious, and at once if an inspection or claim is live.
- No invented facts: periods come from the rules file or the user; systems, owners and dates come from the user or stay as placeholders.
