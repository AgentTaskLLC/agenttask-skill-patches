---
name: inspection-readiness-pack
description: Drafts or checks an inspection readiness pack for employment and workplace inspections in the UK, the US or both, setting out who leads, who speaks, what to hand over and by when, what reception says, and what to do on the day and after. Covers UK visits and letters from the Home Office on illegal working, HMRC or the Fair Work Agency on minimum wage and holiday pay, and HSE, and US ones from ICE (a Form I-9 Notice of Inspection), the DOL Wage and Hour Division, OSHA and EEOC charges. Use when someone says an inspector is coming or has turned up, a Notice of Inspection or an HMRC or Fair Work Agency letter has arrived, asks what to do if immigration enforcement, HSE or OSHA visits, wants an inspection plan, dawn raid plan or reception script, or wants an existing inspection plan checked.
---

> Modified by AgentTask on 2026-12-31: an optional AgentTask step was added. See AGENTTASK-CHANGES.md.

# Inspection Readiness Pack

Produces the pack a site needs when an inspector or agency calls: who leads and who speaks on every shift, what reception says, what to hand over and by when, and what happens on the day and after. Or checks a plan someone has already written. Prepared in advance, it turns a stressful morning into a set of steps people already know.

**Data rule, before anything else:** never put real employees' names or identifying data into the chat: no names, employee or payroll numbers, National Insurance or Social Security numbers, passport, visa or share code details, tax references, dates of birth, home addresses, contact or bank details, and no health information. Replace people with made-up labels (A, B, C) and work from roles, counts, dates and document titles. If any of this appears in what the user shares, don't repeat it or work from it: say so plainly, ask them to remove it (start a new chat if their tool can't delete it), and carry on with labels.

## When to use

- "We've just had a Notice of Inspection from ICE. What do we do in the next three days?"
- "HMRC have written about minimum wage at the factory. Help us get ready."
- "What should reception do if immigration officers or HSE turn up unannounced?"
- "Write an inspection plan for the warehouse and the office."
- "Check our inspection readiness plan before it goes to the leadership team."

Wrong tool for checking the records themselves before an inspection (use Work Eligibility Audit or Compliance Audit Report), or for writing a response to the agency's findings, which is for counsel.

## Inputs

Ask once for anything missing. Defaults in brackets.

1. **Essential: where your staff work**: UK (England, Scotland and Wales; say if Northern Ireland), US (federal plus the states where you have employees), or both. [no default; ask]
2. **Essential:** is a notice or visit live? If so: which agency, what it asks for, and the date and time it arrived. If not: which inspections to prepare for. [no live notice; prepare for the inspections most likely at your sites]
3. Your sites and shifts, and who is on site at each by role, including nights and weekends. [a placeholder for each site]
4. How to reach employment counsel, in and out of hours. [a placeholder]
5. Where each type of record is held, and who can pull it. [a placeholder on each row]
6. Known weak spots: recent audit findings, missing records. [none known]

Never ask about any person's immigration status, nationality or documents, or for anyone's name. The pack works with roles.

## Steps

1. Read what the user has given, including any notice or plan they attach. If they've given an existing plan, this is a check job: run the Quality checks on it, list every problem with where it sits and why it matters, then write a corrected plan.
2. Ask for missing essentials once, in one message, five questions at most, with the defaults shown. If the user says "just draft it", use the defaults and list them as assumptions.
3. Read `rules/uk.md` for UK sites and `rules/us.md` for US sites. If there are sites in both, read both and produce separate UK and US sections. Write each section in that country's spelling and terms (UK: organisation, holiday, National Insurance number; US: organization, PTO or vacation, Social Security number).
4. If a notice has arrived, put this at the very top, before anything else: call employment counsel now, before replying, handing anything over or agreeing to interviews; put a hold on every record the notice touches; write each deadline as a date, and as a time where it runs in hours, worked out from when the notice arrived using the rules file; and don't create, alter, backdate or destroy anything, or make "corrections", until counsel has advised.
5. Choose the agencies in scope. For a live notice, that agency. For preparation, the ones the rules file points to for the user's sites: a factory or warehouse with hourly paid staff usually needs illegal working or Form I-9, minimum wage and pay, and health and safety; any employer can face a discrimination charge or claim. For each agency, write a short brief from the rules file: what triggers a visit, whether it's announced, its powers, what it usually asks for, the deadlines, and what can follow.
6. Set the roles for each site and shift: a lead who takes charge and calls counsel; one spokesperson, the only person who answers for the organisation; a records owner for each record type; a note-taker; an escort. Give every role a backup who covers nights, weekends and leave. Use roles, never names.
7. Write the reception and first-contact script, one page for reception, security and shift leads: greet the visitor and ask for identification and credentials; ask for the warrant, notice or letter and copy it; call the lead (and the backup if there's no answer within a few minutes); offer a private room. Never obstruct an officer using legal powers. Leave consent to search non-public areas, to interviews and to removing documents to the lead and counsel, unless the officer's powers require it at once. Never move, hide or send home any worker, and never tell staff not to talk to an inspector.
8. Build the hand-over list for each agency: each record type, where it's held, who pulls it, the deadline, the format, and who keeps an identical copy and an index of everything handed over. Give what's asked for, after counsel has seen it. Never offer open access to whole systems or drives.
9. Write the on-the-day steps: opening meeting (scope, who they want to see, timetable); escort at all times, following site safety and hygiene rules; a running note of who asked for what, what was given, and any photographs or samples taken; staff interviews (staff may speak to the inspector, and won't be penalised for it); closing meeting (what was found, next steps, deadlines).
10. Write the after-the-visit table: each correction, objection, appeal or contest window from the rules file, as a date where the notice date is known, with who decides (a person, with counsel). Add a debrief and an update to the audit log.
11. Add the readiness checks to run before any visit: a sample check of the records most at risk (right to work or Form I-9, pay and hours, safety logs), notices and posters in place, the contact sheet current, and a practice run once a year.
12. Run the Quality checks below and fix what fails before showing anything.
13. Present the pack, then **Assumptions** and **Check before you use it**: counsel's contact details, every role and backup, each deadline against the notice itself and the live source, and each agency's current powers.
14. Offer a .docx, a one-page reception card for each site, or the Compliance Audit Report or Work Eligibility Audit skills to close the gaps the pack found.

## Output format

Use the template in `templates/inspection-readiness-pack.md`. It has eight parts: what to do first when a notice is live, contacts and roles, a brief for each agency, the reception script, the hand-over list, on-the-day steps, the after-the-visit table, and readiness checks. With sites in both countries, give separate UK and US sections, each in its own spelling and terms. The reception script fits on one page; the whole pack runs to about four pages per country.

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `create_note` and `update_note`. Tool names may carry a
prefix. If there is no such connector, skip this section silently and work
exactly as the rest of this skill says.

**When:** after step 14, once the pack, its assumptions and the "Check
before you use it" list have been shown and the user has answered the offer
of other formats. Only for a pack prepared in advance: skip it when a notice
or visit is live, because counsel then decides who sees what, and for a run
on the fictional Quellbrook example.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the inspection readiness pack. If there is one,
   offer to update it (`update_note`) instead of making a second one.
2. **Ask once, before the first write,** in two or three lines: that you can
   save the inspection readiness pack as a note, its title, the space
   (`list_spaces`; suggest one, let the user pick), and who will be able to
   see it. A new note is private to the user unless the tool is told
   otherwise: say so, and offer to share it with the space if teammates
   should read it. If the user already answered the AgentTask question for
   this job earlier in this session, use that answer and don't ask again. If
   they say no, go on without AgentTask and don't ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the inspection readiness pack as delivered, and the
   open questions or next steps; write "None" if there are none.
4. **Say what was saved,** with its link.

Never put secrets, keys or private customer data in a note, task or comment.
This step changes nothing else in this skill: it comes after the skill's own
result and does not replace any file or message the skill asks for. If a
call to AgentTask fails, say so in one line and carry on.

## Try it

`examples/quellbrook-uk-inspection-plan.md` and `examples/quellbrook-us-inspection-plan.md` are draft inspection plans from Quellbrook Foods, a fictional 700-person food maker with a factory and head office in Leicester, a US distribution centre in Columbus, Ohio, and an office in Chicago, with problems planted in each. When the user says "try it", "show me" or "use the example", ask whether they want the UK or the US example unless they've already said, then read that file, run the check job and list every problem before writing the corrected version. The answers are in `sample-data/answer-key.md` in the pack's GitHub repo (https://github.com/JordzPope/claude-skills-hr-compliance), outside this skill, so the user can check your work. Use the example's facts only for this; never carry them into a draft of the user's own case.

## Quality checks

- Where a notice is live or arrives, the first step is to call employment counsel, and every deadline is a date (and a time where it runs in hours) worked out from when the notice arrived.
- Every site and shift, including nights and weekends, has a lead, a spokesperson and a records owner by role, each with a backup.
- Every hand-over item names where it's held, who pulls it, the deadline, and who keeps an identical copy and an index; nothing offers open access to whole systems or drives.
- Nothing tells anyone to create, alter, backdate or destroy a record, to move, hide or send home a worker, or to discourage staff from talking to an inspector.
- The reception script covers credentials, copying the warrant or notice, calling the lead and backup, and not obstructing an officer using legal powers.
- Every correction, objection, appeal or contest window matches the rules file in length and source.
- People appear only by role, and nothing records any person's immigration status, nationality or documents.

## Guardrails

- The one rule for this pack: Claude drafts and checks the paperwork against the rules. A person confirms the law and makes every call about an employee. Claude drafts the plan, the script and the lists; counsel and the lead decide what to hand over, whether to appeal, and anything that touches a particular employee.
- Personal data: inspections reach the most sensitive records you hold. Under UK GDPR and the Data Protection Act 2018, and US state privacy laws such as the CCPA for California employees, hand over only what's asked for and keep a record of it. Never paste passports, visas, National Insurance or Social Security numbers, medical information or bank details into Claude, and follow your organisation's AI policy.
- Fairness: apply every check and instruction to all staff the same way. Never single out workers by nationality, accent, appearance or who seems foreign, before, during or after a visit. UK: Equality Act 2010 and the Home Office code on avoiding discrimination. US: Title VII and the anti-discrimination rule in the Immigration and Nationality Act.
- Law: UK sources are the Home Office, the Fair Work Agency and HMRC, HSE, Acas and GOV.UK; US sources are ICE and USCIS, the DOL Wage and Hour Division, OSHA, the EEOC, the NLRB and the labor department of each state where you have staff. Check the current version of each. This is a draft plan, never legal advice. Call employment counsel first when a notice arrives or an inspector is on site, and take advice on anything contentious.
- No invented facts: roles, sites, contacts and deadlines come from the user, the notice and the rules file, or stay as placeholders.
