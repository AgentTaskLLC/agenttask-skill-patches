---
name: work-eligibility-audit
description: Audits right to work records (UK) or Form I-9 records (US) from an anonymised record list, or checks an audit someone has already done, flagging checks made after the start date, missing copies or online check results, unrecorded check dates, overdue follow-up checks or reverifications, rechecks the rules forbid, extra documents asked for, groups checked differently and retention gaps, then sets a fix plan with owners and dates. Use when an HR manager, HR adviser, HR generalist or people operations lead asks for a right to work audit, an internal I-9 audit, a check of right to work or I-9 files before a Home Office or ICE visit, a list of follow-up checks or reverifications due, or how to fix right to work or I-9 mistakes without making them worse.
---

> Modified by AgentTask on 2026-12-31: an optional AgentTask step was added. See AGENTTASK-CHANGES.md.

# Work Eligibility Audit

Produces an audit of your right to work records (UK) or Form I-9 records (US): every gap in an anonymised record list, the rule it breaks, how serious it is, and a fix plan with owners and dates. Or checks an audit someone else has written. It finds what an inspector would find while there's still time to put it right, and it leaves every judgement about a person's immigration status to the people and processes that own it.

**Data rule, before anything else:** never put real employees' names or identifying data into the chat: no names, employee or payroll numbers, National Insurance or Social Security numbers, passport, visa or share code details, tax references, dates of birth, home addresses, contact or bank details, and no health information. Replace people with made-up labels (A, B, C) and work from roles, counts, dates and document titles. If any of this appears in what the user shares, don't repeat it or work from it: say so plainly, ask them to remove it (start a new chat if their tool can't delete it), and carry on with labels.

## When to use

- "We think a Home Office visit is coming. Can you go through our right to work records?"
- "Run an internal I-9 audit on this export from our HR system."
- "Which right to work follow-up checks are due before the end of March?"
- "Some of our I-9s had Section 2 done late. How do we fix them without backdating?"
- "Check this right to work audit our HR adviser did before it goes to the Group Head of People."

Wrong tool for deciding whether a person has the right to work. That belongs to whoever does the check, using the Home Office or USCIS process, and to immigration counsel. For the checks a new starter needs in week one, use Onboarding Compliance Checklist.

## Inputs

Ask once for anything missing. Defaults in brackets.

1. **Essential: where your staff work:** UK (England, Scotland and Wales; say if Northern Ireland), US (federal plus the states where you have employees), or both. [no default; ask]
2. **Essential:** the anonymised record list, one row per person: made-up reference, site, start date (US: first day of employment), how the check was done (UK: manual documents, Home Office online check or digital identity check; US: the document titles recorded in Section 2), the date of the check (US: the Section 1 and Section 2 dates), whether the copy or online result is held and dated, any permission or document expiry date, follow-up checks or reverifications done, and the leaving date for leavers. [an export from your HR system with those columns]
3. Scope. [everyone who started in the last 24 months, everyone with a time-limited permission or an expiring document, and leavers whose records are still held]
4. How you check. [UK: manual checks and the Home Office online service; US: paper Forms I-9, no E-Verify, an authorised representative for remote hires]
5. Who owns the fixes, and by when. [the HR manager; overdue follow-up checks or reverifications within 5 working days, everything else within 30 days]

Never ask for names, nationality, copies of documents, document numbers, share codes, A-Numbers, National Insurance numbers or Social Security numbers. The audit runs on dates, document titles and yes or no fields. If the user pastes any of these, work from the made-up reference instead, say you've done so, and suggest they delete the message.

## Steps

Numbers in square brackets in these steps and the Quality checks are defaults. Use the user's own figure if they give one; otherwise use the default without asking.

1. Read what the user has given, including any attached export. If they've given an audit someone has already done, this is a check job: run the Quality checks on it, list every problem with where it sits and why it matters, then write a corrected audit.
2. Ask for missing essentials in one message, five questions at most, showing the defaults. If they say "just draft it", use the defaults and list the assumptions.
3. Read `rules/uk.md` for UK staff and `rules/us.md` for US staff. If staff are in both, read both and write a separate UK audit and US audit. Write each in that country's spelling and terms (UK: organisation, right to work check, statutory excuse, National Insurance number; US: organization, Form I-9, reverification, Social Security number). Take every deadline and retention period from the rules file. If today is more than six months after the date at the top of a rules file, say so at the top of the audit. Right to work rules are the same across the UK, Northern Ireland included.
4. Fix the audit date, then test every record in scope against the same elements, in this order.
   - **UK:** the check was made before the start date; the method fits the person's evidence (manual check of original documents, Home Office online check with a share code, or a digital identity check for British and Irish passport holders); the copy or online profile page is held; the date of the check is recorded; time-limited permission has a follow-up check made before it ran out, or booked; the copy is kept for the employment plus two years and deleted after.
   - **US:** Section 1 completed by the end of the first day of employment; Section 2 within three business days of it; the documents are one from List A, or one from List B plus one from List C, and no more; reverification (Supplement B) made on or before any expiry that needs it, and none made for anyone the rules say is never reverified; an E-Verify case within three business days where E-Verify is used; the form kept until the later of three years from hire or one year after leaving, then destroyed.
5. Look across the records for patterns as well as single gaps: one site or one recruiter with all the late checks, a group never checked, extra documents asked of some people, copies kept for some and not others, a retention rule that's wrong. A pattern needs a process fix and can be discrimination, so record it as a finding of its own.
6. Rate each finding. **High:** no statutory excuse or no valid Form I-9 for someone working now, an overdue follow-up check or reverification, a group checked differently from everyone else, a reverification the rules forbid, or a late Section 1 or Section 2 (a substantive violation that can be fined even after it's corrected). **Medium:** a defect that can be put right now, such as an unrecorded check date or extra documents recorded. **Low:** filing and retention.
7. Write the fix for each finding from the fix rules in the rules file. A fix acts on the record: a fresh check made now and dated today, a correction initialled and dated with a note attached, a follow-up check booked. Never backdate anything, and never ask a person for a particular document or for more documents than the check needs. Where a follow-up check or reverification is overdue, the fix is to contact the person, make the check now (UK: the online service, or the Employer Checking Service if they have an application pending) and refer any doubt to the HR manager and immigration counsel. Write findings about records and process only. No finding says or suggests that someone lacks the right to work, and the audit recommends no step about the person (suspension, dismissal, a change of pay); people decide those, with advice.
8. Build the forward schedule: every follow-up check or reverification due in the next [six] months, with the date it's due, a reminder [30] days before, and an owner.
9. Write the process fixes that stop the gaps coming back: the check booked before the start date as part of the offer process, an expiry calendar, one method for everyone at the same stage, a destroy date on every leaver's record.
10. Run the Quality checks and fix what fails.
11. Present the audit, then **Assumptions** and **Check before you use it**: the current Home Office employer's guide or USCIS Handbook for Employers, any state E-Verify or Form I-9 rules for every state where you hire, and that someone has looked at the original record behind each finding.
12. Offer a .docx, a one-page summary for leadership, or the Onboarding Compliance Checklist skill to stop late checks at source.

## Output format

**Work eligibility audit: [UK / US], [scope], audit date [date]**

1. **Summary:** records audited [n]; records with findings [n]; High [n], Medium [n], Low [n]; the patterns found; anything that needs action this week.
2. **Findings**

   | # | Record | Site | Gap found | Rule (source) | Rating | Fix | Owner | Fix by |
   | --- | --- | --- | --- | --- | --- | --- | --- | --- |

3. **Patterns and process fixes**

   | Pattern | Records | Why it matters | Process change | Owner | By |
   | --- | --- | --- | --- | --- | --- |

4. **Follow-up checks or reverifications due** (next [six] months)

   | Record | Permission or document ends | Check by | Reminder | Owner |
   | --- | --- | --- | --- | --- |

5. **Retention:** each leaver's record with the date it can be destroyed, and any held past that date or destroyed too early.
6. **Assumptions** and **Check before you use it.**

Records appear by made-up reference only. For both countries, the UK audit comes first, then the US audit. Two pages per country at most, excluding the findings table.

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `list_task_groups`, `create_note`, `create_task`,
`create_subtask` and `link_entities`. Tool names may carry a prefix. If
there is no such connector, skip this section silently and work exactly as
the rest of this skill says.

**When:** once the audit (or the corrected version, in a check job) has been
presented with the Assumptions and Check before you use it lists (step 11),
and after the follow-up offer in step 12. Name records only by their made-up
reference. Skip it for the Try it example.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the work eligibility audit and for a task about
   the same work. If either exists, show it and offer to update or reuse it.
2. **Ask once, for both, before the first write,** in two or three lines:
   that you can save the work eligibility audit as a note and create one
   task with one subtask for each of the findings to fix and follow-up
   checks due, linked to the note; the space and group (`list_spaces`,
   `list_task_groups`; suggest one, let the user pick); and who will be able
   to see the note. A new note is private to the user unless the tool is
   told otherwise: say so. The user may take one part and drop the other. If
   they already answered the AgentTask question for this job earlier in this
   session, use that answer and don't ask again. If they say no, go on
   without AgentTask and don't ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the work eligibility audit as delivered, and the open
   questions or next steps; write "None" if there are none.
4. **Create the task** (`create_task`, then `create_subtask` for each of the
   findings to fix and follow-up checks due, in the order and with the
   titles used in the work eligibility audit), with one sentence on the goal
   in its description, and link the note to it (`link_entities`). When
   reusing a task, add only the subtasks it lacks. If the note is private
   and the task is not, say so: teammates who open the task cannot read the
   note.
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

There are two fictional record lists from Quellbrook Foods, a 700-person food maker with a factory in Leicester and a warehouse in Columbus, Ohio, each with problems planted in it: `examples/quellbrook-uk-right-to-work-records.md` and `examples/quellbrook-us-i9-records.md`. When the user says "try it", "show me" or "use the example", ask whether they want the UK or the US example unless they've already said, then read that file, run the check job on it (test every record as step 4 sets out) and list every problem you find before writing the audit and fix plan. The answers are in `sample-data/answer-key.md` in the pack's GitHub repo (https://github.com/JordzPope/claude-skills-hr-compliance), outside this skill, so the user can check your work. Use the example's facts only for this; never carry them into a draft of the user's own case.

## Quality checks

- Every record in scope is tested against every element in step 4 for its country, and the summary counts match the record list.
- Every check date is compared with the start date (UK) or the first day of employment (US), and every destroy date is worked out from the rule in the rules file.
- Every time-limited permission or expiring employment authorisation has a follow-up check or reverification date. Anyone the rules say is never rechecked has none scheduled, and any recheck already made for them is a finding.
- Any sign that people were checked differently (by site, recruiter, apparent nationality, or copies kept for some only) appears as a finding.
- Every finding names the record by made-up reference only and gives the rule with its source, a fix, an owner and a fix-by date.
- No fix backdates a record, asks for a particular document or extra documents, or runs E-Verify on existing employees.
- No line states or suggests a person's immigration status; findings describe the record and the process.

## Guardrails

- The one rule for this pack: Claude drafts and checks the paperwork against the rules. A person confirms the law and makes every call about an employee. This audit checks records and process. The person doing each check confirms the right to work through the official process, and HR, with counsel, decides anything that affects an employee.
- Personal data: work from made-up references, dates and document titles. Never paste passports, visas, eVisa details, National Insurance numbers, Social Security numbers, medical information or bank details. Right to work and Form I-9 records are personal data under UK GDPR and the Data Protection Act 2018; in the US, state privacy laws apply, including the CCPA for California employees. Follow your organisation's AI policy.
- Fairness: apply every check the same way to everyone, whatever their name, accent or apparent nationality, and audit everyone or a random sample. In the UK, checking some people and not others can be race discrimination under the Equality Act 2010, and the Home Office has a code of practice on avoiding it. In the US, Title VII and the anti-discrimination provision of the Immigration and Nationality Act (enforced by the Department of Justice's Immigrant and Employee Rights Section) cover citizenship and national origin discrimination, and asking for more or different documents than the rules need is document abuse.
- Law: UK: the Immigration, Asylum and Nationality Act 2006, and the Home Office employer's guide to right to work checks and its codes of practice, on GOV.UK. US: the Form I-9 instructions, the USCIS Handbook for Employers (M-274) and E-Verify guidance, plus state law where you hire. Check the current versions. This is a draft, never legal advice; take advice from immigration or employment counsel on anything contentious and before any step that affects an employee.
- No invented facts: dates, documents and expiries come from the record list or stay as placeholders. Never fill a blank field with a guess.
