---
name: compliance-obligations-register
description: Drafts or checks an HR compliance obligations register for an employer in the UK, the US or both, listing every employment law obligation that applies by site, state and headcount, with the rule, who it covers, the evidence of compliance, one owner and a review date. Use when an HR manager, HR adviser, people operations lead or HR compliance specialist asks for a compliance register, an employment law register, a legal register for HR, a list of every employment law that applies to us, an HR compliance checklist by site or state, or a check of an existing register for missing obligations, blank owners and out-of-date rules.
---

> Modified by AgentTask on 2026-12-31: an optional AgentTask step was added. See AGENTTASK-CHANGES.md.

# Compliance Obligations Register

Produces the register an HR team runs compliance from: every employment rule that applies to the organisation, set out by country, site and headcount, each with the rule in one line, who it covers, the evidence that proves it, one owner and a review date. Or checks a register someone already keeps for missing obligations, blank owners and rules that have since changed. It gives the team one list to plan audits, calendars and briefings from.

**Data rule, before anything else:** never put real employees' names or identifying data into the chat: no names, employee or payroll numbers, National Insurance or Social Security numbers, passport, visa or share code details, tax references, dates of birth, home addresses, contact or bank details, and no health information. Replace people with made-up labels (A, B, C) and work from roles, counts, dates and document titles. If any of this appears in what the user shares, don't repeat it or work from it: say so plainly, ask them to remove it (start a new chat if their tool can't delete it), and carry on with labels.

## When to use

- "We've just hired our first people in Texas. What employment laws now apply to us?"
- "Build an HR compliance register for our UK factory and head office."
- "We have remote staff in five US states. List every obligation and who owns it."
- "Check our legal register. I think half of it is out of date."
- "Our auditors want to see how we track employment law obligations, site by site."

Wrong tool for the dates each obligation falls due (use Compliance Calendar), for what one new law changes (use Law Change Briefing) or for whether growth has switched on a new duty (use Headcount Threshold Check).

## Inputs

Ask once for anything missing. Defaults in brackets.

1. **Essential: where your staff work**: UK (England, Scotland and Wales; say if Northern Ireland), US (federal plus the states where you have employees), or both. [no default; ask]
2. **Essential:** each legal employer, each site (for the US, each state and any city with its own rules, such as Chicago or New York City) and the headcount at each. [no default; ask]
3. The groups you employ or engage: full-time, part-time, irregular-hours or bank staff, agency workers, contractors, apprentices, under-18s, night workers, drivers, remote staff. [full-time and part-time employees only]
4. Anything that brings extra rules: shift or night work, warehousing or manufacturing, driving for work, a recognised union, federal contracts, benefit plans. [office and operations work; no union; no federal contracts]
5. An existing register, audit or policy list to build on or check. [none; build from the rules files]
6. Who can own items, by role. [HR manager for people rules, payroll lead for pay and tax, site manager for health and safety, finance lead for insurance; all marked as proposed]

Never ask for names, National Insurance or Social Security numbers, immigration documents, health information or any one person's pay. The register works at the level of sites and groups.

## Steps

Numbers in square brackets in these steps and the Quality checks are defaults. Use the user's own figure if they give one; otherwise use the default without asking.

1. Read what the user has given, including any attached register, audit, org chart or policy list. If they've given an existing register, this is a check job: run the Quality checks on it, list every problem with the row it sits in and why it matters, then write a corrected register.
2. Ask for missing essentials in one message, five questions at most, showing the defaults. If they say "just draft it", use the defaults and list them as assumptions.
3. Read `rules/uk.md` if any staff work in the UK and `rules/us.md` if any work in the US. If staff are in both, read both and produce separate UK and US sections. Write each section in that country's spelling and terms: UK sections say organisation, holiday and National Insurance number; US sections say organization, PTO or vacation and Social Security number. If anyone works in Northern Ireland, say the UK rules file covers Great Britain and mark each Northern Ireland row "check nidirect and the Labour Relations Agency".
4. Map the scope before writing a single row: each legal employer, each site with its headcount, and each group of workers. For the US, list federal first, then every state where at least one employee works (remote staff bring their home state's law with them), then any city with its own ordinances.
5. Work through the topics in this order so nothing is skipped: hiring and right to work; contracts and worker status; pay and minimum wage; working time, holiday or PTO; sick pay and family leave; equality, harassment and pay reporting; health and safety; pensions and benefits; data protection and privacy; consultation, unions and layoffs; ending employment; notices, posters and records. For each topic, take every rule in the rules file that applies to the sites, headcounts and groups in scope. Where a rule doesn't apply, add it to the scope notes with the reason ("WARN: fewer than 100 employees").
6. Check the groups one at a time. Agency workers, irregular-hours staff, contractors, night workers, under-18s and remote staff in each state carry rules written for them; each group the user named needs those rules in rows of their own.
7. Write each obligation as one row: what must be done, in one plain sentence with the figure or deadline where there is one; the law and its primary source; who it applies to (country, entity, site or state, group, threshold); the evidence that proves it (a document, record, report or system log someone could pull today); one owner by role; a status of in place, gap or not known; a next review date.
8. Give every row one owner by role. A team ("HR"), a group ("all managers"), two roles or a blank cell fails. Where the user hasn't said who owns a row, propose a role and mark it "(proposed)".
9. Set review dates within [12] months for every row, and before the change date where the rules file says a figure or law changes on a set date (UK minimum wage each 1 April, the Employment Rights Act 2025 phases, US state changes on 1 January and 1 July). Put rules that are expected but not yet law in the Expected changes list, never in the register.
10. In a check job, compare every figure, threshold and date in the user's register with the rules file. Flag anything that differs as out of date and give the current figure with its source. Then list every obligation the scope calls for that the register leaves out.
11. Run the Quality checks and fix what fails.
12. Present the register, then **Assumptions** and **Check before you use it**: the headcounts and groups, each proposed owner, every row marked "check", and the live source for each figure before anyone relies on it.
13. Offer a .docx or a table ready to paste into a spreadsheet, then the Compliance Calendar skill to turn the deadlines and review dates into a dated year, or the Headcount Threshold Check if a site is growing.

## Output format

**Compliance obligations register: [organisation]** · Prepared by [role], [date] · Rules current to [month year] · Next full review: [date]

**Scope:** [legal employers]; [sites with headcount]; [nations or states, and cities]; [groups of workers]. Left out, with reason: [rule: reason].

One section per country, UK first when there are both.

**[UK or US] obligations**

| Ref | Topic | Obligation | Law and source | Applies to | Evidence | Owner (role) | Status | Next review |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [UK-01] | [topic] | [what must be done, with the figure] | [law; primary source] | [entity, site or state, group] | [record someone could pull today] | [role] | [in place / gap / not known] | [month year] |

Number rows UK-01, UK-02 or US-01, US-02. In the US section, group rows under Federal, then one heading per state, then cities.

**Expected changes (not yet law)**

| Change | Expected when | Source | Who watches it (role) |
| --- | --- | --- | --- |

**Gaps to act on:** each row with status gap or not known, with the next step, an owner and a date.

Keep each obligation to one line of the table. Where two owners share a rule, split it into two rows.

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `list_task_groups`, `create_note`, `create_task`,
`create_subtask` and `link_entities`. Tool names may carry a prefix. If
there is no such connector, skip this section silently and work exactly as
the rest of this skill says.

**When:** after step 12, once the register, **Assumptions** and **Check
before you use it** have been presented. In step 13, offer AgentTask as an
alternative in that same question, next to the .docx and spreadsheet table,
not as a second question. If there are no gaps to act on, offer only the
note. Skip it for the fictional "try it" example.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the compliance obligations register and for a
   task about the same work. If either exists, show it and offer to update
   or reuse it.
2. **Ask once, for both, before the first write,** in two or three lines:
   that you can save the compliance obligations register as a note and
   create one task with one subtask for each of the gaps to act on, linked
   to the note; the space and group (`list_spaces`, `list_task_groups`;
   suggest one, let the user pick); and who will be able to see the note. A
   new note is private to the user unless the tool is told otherwise: say
   so, and offer to share it with the space if teammates should read it. The
   user may take one part and drop the other. If they already answered the
   AgentTask question for this job earlier in this session, use that answer
   and don't ask again. If they say no, go on without AgentTask and don't
   ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the compliance obligations register as delivered, and
   the open questions or next steps; write "None" if there are none.
4. **Create the task** (`create_task`, then `create_subtask` for each of the
   gaps to act on, in the order and with the titles used in the compliance
   obligations register), with one sentence on the goal in its description,
   and link the note to it (`link_entities`). When reusing a task, add only
   the subtasks it lacks. If the note is private and the task is not, say
   so: teammates who open the task cannot read the note.
5. **Leave everything open.** Don't assign, start or close anything.
6. **Say what was saved, created and linked,** with codes or links.

Never put secrets, keys or private customer data in a note, task or comment.
This step changes nothing else in this skill: it comes after the skill's own
result and does not replace any file or message the skill asks for. If a
call to AgentTask fails, say so in one line and carry on.

## Try it

`examples/quellbrook-uk-register.md` and `examples/quellbrook-us-register.md` are draft registers from Quellbrook Foods, a fictional 700-person food maker with a factory and head office in Leicester, a distribution centre in Columbus, Ohio, an office in Chicago and remote sales staff in five US states. Each has problems planted in it. When the user says "try it", "show me" or "use the example", ask whether they want the UK or the US example unless they've already said, then read that file, run the check job and list every problem before writing the corrected version. The answers are in `sample-data/answer-key.md` in the pack's GitHub repo (https://github.com/JordzPope/claude-skills-hr-compliance), outside this skill, so the user can check your work. Use the example's facts only for this; never carry them into a draft of the user's own case.

## Quality checks

- Every site, state and group in the scope is covered: each US state with an employee has its own block, each group the user named has the rules written for that group, and every rule the headcount switches on is in the register or listed under Left out with a reason.
- Every row has exactly one owner by role. No team, group, pair of roles or blank; a proposed owner is marked "(proposed)" and listed under Check before you use it.
- Every figure, threshold and date matches the current rules file and names its primary source. Nothing superseded remains, such as a minimum wage rate from an earlier year or a rule that has since changed.
- Every row names evidence someone could pull today.
- Every row has a next review date within [12] months, and rows tied to a scheduled change are reviewed before it.
- Changes that are proposed or expected sit only in the Expected changes list.
- No names, ID numbers or details about one person appear anywhere.

## Guardrails

- The one rule for this pack: Claude drafts and checks the paperwork against the rules. A person confirms the law and makes every call about an employee. This register lists obligations and evidence; the HR manager, with employment counsel where needed, confirms each rule applies, and each owner decides how it's met.
- Personal data: work at the level of sites and groups, and follow your organisation's AI policy. Never paste passports, visas, National Insurance or Social Security numbers, medical information or bank details. In the UK, staff data falls under UK GDPR and the Data Protection Act 2018; in the US, state privacy laws such as the CCPA cover the personal information of California employees.
- Fairness: apply every obligation the same way to everyone it covers, whatever their contract type or site. In the UK that includes the Equality Act 2010. In the US it includes Title VII and the anti-discrimination provision of the Immigration and Nationality Act, so work eligibility checks run the same way for every new hire, whatever their citizenship or national origin.
- Law: UK rows rest on GOV.UK, legislation.gov.uk, Acas, HMRC, the Home Office, the ICO, HSE, the EHRC and The Pensions Regulator; US rows rest on the DOL, EEOC, USCIS, IRS, NLRB, OSHA and each state's labor department. The rules files are current to November 2026, so check the current version at the source before relying on a row. This is a draft register, never legal advice; take advice from employment counsel on anything contentious.
- No invented facts: headcounts, sites, owners, evidence and dates come from the user or stay as placeholders, and every rule comes from the rules files or is marked "check".
