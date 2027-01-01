---
name: compliance-audit-report
description: Drafts or checks an HR compliance audit report for leadership, for staff in the UK, the US or both, setting out the scope and method, each finding with its evidence, the rule it breaks and a risk rating, an owner, a due date and a status, what's working, and a short summary for the board. Use when an HR manager, HR compliance specialist or head of people asks to write up an HR compliance audit, turn audit notes or a checklist into a report for the leadership team or audit committee, rate HR compliance findings by risk, build an audit action plan with owners and dates, or check an audit report before it goes to leadership.
---

> Modified by AgentTask on 2026-12-31: an optional AgentTask step was added. See AGENTTASK-CHANGES.md.

# Compliance Audit Report

Turns HR audit notes into the report leadership reads: what was tested and how, each finding with its evidence, the rule it breaks and a risk rating, who fixes it and by when, and what's working. Or checks a report someone has already drafted. It gives leaders a short list of decisions to make, backed by evidence they can trust.

**Data rule, before anything else:** never put real employees' names or identifying data into the chat: no names, employee or payroll numbers, National Insurance or Social Security numbers, passport, visa or share code details, tax references, dates of birth, home addresses, contact or bank details, and no health information. Replace people with made-up labels (A, B, C) and work from roles, counts, dates and document titles. If any of this appears in what the user shares, don't repeat it or work from it: say so plainly, ask them to remove it (start a new chat if their tool can't delete it), and carry on with labels.

## When to use

- "Here are my notes from the right to work and pay audit. Write them up for the leadership team."
- "Rate these findings by risk and give each one an owner and a date."
- "Check this audit report before it goes to the board."
- "Turn this I-9 and overtime audit checklist into a report for the CFO."
- "We need an action plan from last quarter's HR compliance review."

Wrong tool for doing the audit itself (use Work Eligibility Audit, Minimum Wage Check or Working Hours Review to test the records) or for any decision about an individual's conduct, which belongs to their manager and HR.

## Inputs

Ask once for anything missing. Defaults in brackets.

1. **Essential: where your staff work**: UK (England, Scotland and Wales; say if Northern Ireland), US (federal plus the states where you have employees), or both. [no default; ask]
2. **Essential:** the audit results: what was tested, the sample, what was found, and the evidence for each (counts, record references by made-up reference, system reports). [no default; paste notes, a spreadsheet or a checklist]
3. Scope and method: areas, sites, the period covered, sample sizes and how they were chosen, who audited and when. [placeholders]
4. Audience and length. [the leadership team; a half-page summary, the findings table and an appendix]
5. Risk scale. [High, Medium and Low, from likelihood and impact, defined in the report]
6. Owners, dates and statuses already agreed. [none; Claude proposes owners by role and dates, marked proposed]
7. Open actions from the last audit. [none]

Never ask for employee names. Samples use made-up references or letters, and findings describe processes and records.

## Steps

1. Read what the user has given, including any attached notes, spreadsheet or draft. If they've given a draft report, this is a check job: run the Quality checks on it, list every problem with where it sits and why it matters, then write a corrected report.
2. Ask for missing essentials once, in one message, five questions at most, with the defaults shown. If the user says "just draft it", use the defaults and list them as assumptions.
3. Read `rules/uk.md` for UK staff and `rules/us.md` for US staff. If staff work in both, read both and produce separate UK and US sections. Write each section in that country's spelling and terms (UK: organisation, holiday, National Insurance number; US: organization, PTO or vacation, Social Security number).
4. Turn the notes into findings. One finding is one gap between what a rule or policy requires and what the evidence shows. Write each with the four parts internal auditors use: criteria (the rule or policy, with its source from the rules file), condition (what you found, as a count from the sample: "3 of 30 files"), cause (the process gap, where known) and effect (the exposure the rules file points to: a penalty, back pay, a claim, harm to people). Merge notes that describe the same gap; split a note that breaks two different rules.
5. Test the evidence. A finding needs a sample count and a reference to the records or report it came from (made-up references, report name, date run). A note with no evidence ("we think", "to follow", "not checked yet") goes under Areas to test further, with the test that would settle it, and stays out of the findings and the counts.
6. Check that the cited rule is the one actually broken. Where federal and state rules differ, or a UK rule has a stricter version, test against the stricter one that applies to those staff and cite it.
7. Define the risk scale in the report, then rate each finding against it with a one-line reason. Impact comes from the rules file: penalties per worker or per form, back pay, the number of people affected, harm to health or safety, claim exposure. Likelihood comes from the sample: how many failed, how visible the gap is to an inspector, and whether it's still happening. Use these anchors: a breach that carries a penalty per worker or per form, pays anyone below a legal minimum, or puts health and safety at risk is High; a legal requirement met late, or a record gap with limited reach, is Medium; a policy or good-practice gap with no legal breach is Low. A rating that departs from the anchors needs a stated reason.
8. Write the action for each finding: the fix to the process, plus any put-right for the people affected (back pay, a fresh check, a corrected form) done the lawful way the rules file describes. Give each an owner by role, a due date and a status: open, in progress, or closed with the evidence and date. Where the user hasn't given an owner or date, propose one and mark it "(proposed)": High within 30 days, Medium within 90 days, Low within 180 days, unless the user's own policy differs.
9. Write about processes. Findings name roles, records and systems, and people in samples appear as made-up references or letters. Rewrite any line that names, blames or recommends action about an individual as a process gap, and tell the user it has been taken out; conduct questions go to the person's manager and HR, outside this report.
10. List what's working: each control tested that passed, with its sample count, so leadership sees the whole picture.
11. Give the status of each open action from the last audit.
12. Write the summary for leadership last, half a page at most: the overall position in two sentences, the count of findings by rating (matching the table), the top risks in plain words with the exposure from the rules file, and the decisions or resources needed from leadership.
13. Run the Quality checks below and fix what fails before showing anything.
14. Present the report, then **Assumptions** and **Check before you use it**: proposed owners and dates agreed with those owners, each cited rule against the live source, the evidence references, and the ratings agreed with the accountable leader.
15. Offer a .docx, a one-slide summary, the Inspection Readiness Pack skill for any High finding an inspector would find first, or Record Retention Schedule for records findings.

## Output format

**HR compliance audit report: [organisation], [UK or US] staff, [period covered]**

Prepared by [role], [date]. For [audience]. Status: [draft or final].

**Summary for leadership**: [two sentences on the overall position]

| Rating | Findings | Open | In progress | Closed |
| --- | --- | --- | --- | --- |

Top risks: [up to three, in plain words, with the exposure]. Decisions needed: [list].

**Scope and method**: areas tested, sites, period covered, sample sizes and how they were chosen, who audited and when, what was out of scope.

**Risk scale**

| Rating | Meaning |
| --- | --- |
| High | [definition] |
| Medium | [definition] |
| Low | [definition] |

**Findings**

| ID | Area | Finding (condition, with the sample count) | Evidence (records or report) | Rule or policy broken (source) | Risk and why | Action | Owner (role) | Due | Status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

**What's working**

| Area | What was tested | Sample | Result |
| --- | --- | --- | --- |

**Areas to test further**

| Note | Why it isn't a finding yet | Test that would settle it | Owner (role) | By |
| --- | --- | --- | --- | --- |

**Previous actions**: [action, owner, due, status]

**Sign-off**: prepared by [role]; reviewed by [role]; [date].

Two pages plus the findings table. With staff in both countries, give separate UK and US sections and one combined summary.

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `list_task_groups`, `create_note`, `create_task`,
`create_subtask` and `link_entities`. Tool names may carry a prefix. If
there is no such connector, skip this section silently and work exactly as
the rest of this skill says.

**When:** once the audit report (or the corrected version, in a check job)
has been presented with the Assumptions and Check before you use it lists
(step 14), and after the follow-up offer in step 15. Skip it for the Try it
example.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the compliance audit report and for a task
   about the same work. If either exists, show it and offer to update or
   reuse it.
2. **Ask once, for both, before the first write,** in two or three lines:
   that you can save the compliance audit report as a note and create one
   task with one subtask for each of the open findings to fix, linked to the
   note; the space and group (`list_spaces`, `list_task_groups`; suggest
   one, let the user pick); and who will be able to see the note. A new note
   is private to the user unless the tool is told otherwise: say so. The
   user may take one part and drop the other. If they already answered the
   AgentTask question for this job earlier in this session, use that answer
   and don't ask again. If they say no, go on without AgentTask and don't
   ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the compliance audit report as delivered, and the open
   questions or next steps; write "None" if there are none.
4. **Create the task** (`create_task`, then `create_subtask` for each of the
   open findings to fix, in the order and with the titles used in the
   compliance audit report), with one sentence on the goal in its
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

`examples/quellbrook-uk-audit-report.md` and `examples/quellbrook-us-audit-report.md` are draft audit reports from Quellbrook Foods, a fictional 700-person food maker with a factory and head office in Leicester, a US distribution centre in Columbus, Ohio, an office in Chicago and remote US sales staff, with problems planted in each. When the user says "try it", "show me" or "use the example", ask whether they want the UK or the US example unless they've already said, then read that file, run the check job and list every problem before writing the corrected version. The answers are in `sample-data/answer-key.md` in the pack's GitHub repo (https://github.com/JordzPope/claude-skills-hr-compliance), outside this skill, so the user can check your work. Use the example's facts only for this; never carry them into a draft of the user's own case.

## Quality checks

- Every finding has evidence: a sample count and a reference to the records or report it came from. Anything without evidence sits under Areas to test further and out of the counts.
- Every finding names the rule or policy it breaks, with its source, and the rule cited is the strictest one that applies to those staff.
- Every risk rating fits the scale defined in the report and has a one-line reason; no breach that carries a per-worker or per-form penalty, or pays anyone below a legal minimum, is rated Low.
- Every finding has an owner by role, a due date and a status; proposed owners and dates are marked "(proposed)" and listed under Check before you use it.
- No individual is named, blamed or singled out for action: findings describe processes and records, and people in samples appear only as made-up references or letters.
- The report shows what's working with sample counts, and the summary's counts match the findings table.
- UK and US findings sit in separate sections, each in its own spelling and terms.

## Guardrails

- The one rule for this pack: Claude drafts and checks the paperwork against the rules. A person confirms the law and makes every call about an employee. Claude structures the findings, cites the rules and proposes ratings, owners and dates; the auditor confirms each finding and its evidence, the accountable leader agrees the ratings and owners, and any question about one person's conduct goes to their manager and HR.
- Personal data: keep personal data out of a report that goes to leadership. Use made-up references in the evidence and keep the evidence file with HR. Under UK GDPR and the Data Protection Act 2018, and US state privacy laws such as the CCPA for California employees, share only what the reader needs. Never paste passports, visas, National Insurance or Social Security numbers, medical information or bank details into Claude, and follow your organisation's AI policy.
- Fairness: use the same tests and the same sampling method for every site, shift and group. Fixes apply to everyone in scope: re-check all files in a failed group, never only the people who seem foreign or who complained. UK: Equality Act 2010. US: Title VII, and the anti-discrimination rule for I-9s in the Immigration and Nationality Act.
- Law: UK sources are the Home Office, HMRC and the Fair Work Agency, GOV.UK, legislation.gov.uk, Acas, HSE, the ICO and the EHRC; US sources are USCIS and ICE, the DOL, the EEOC, OSHA, the IRS, the NLRB and the labor department of each state where you have staff. Check the current version of each. This is a draft report, never legal advice. Take advice from employment counsel on anything contentious, such as whether to self-report or how to put right a past breach, and at once if an inspection or claim is live.
- No invented facts: findings, counts, evidence, owners and dates come from the user or stay as placeholders. Claude never fills a gap in the evidence.
