---
name: headcount-threshold-check
description: Drafts or checks a headcount threshold check for an employer in the UK, the US or both, counting employees the way each law counts them and showing which employment law duties have already switched on, which thresholds are close and what each one triggers, by country, legal employer, site and US state. Use when an HR manager, HR adviser or people operations lead asks which employment laws apply at our size, what changes when we reach 15, 50, 100 or 250 employees, whether we must report our gender pay gap or file an EEO-1, which duties switch on as we grow or hire in a new state, whether agency workers or contractors count, or to check an existing headcount threshold analysis.
---

> Modified by AgentTask on 2026-12-31: an optional AgentTask step was added. See AGENTTASK-CHANGES.md.

# Headcount Threshold Check

Shows which employment duties your headcount has already switched on, which thresholds are close and what each one would trigger, counted the way each law counts. Or checks a threshold analysis someone has already done. It answers "what changes as we grow?" before a new hire, site or state switches a duty on without anyone noticing.

**Data rule, before anything else:** never put real employees' names or identifying data into the chat: no names, employee or payroll numbers, National Insurance or Social Security numbers, passport, visa or share code details, tax references, dates of birth, home addresses, contact or bank details, and no health information. Replace people with made-up labels (A, B, C) and work from roles, counts, dates and document titles. If any of this appears in what the user shares, don't repeat it or work from it: say so plainly, ask them to remove it (start a new chat if their tool can't delete it), and carry on with labels.

## When to use

- "We're about to go past 250 employees in the UK. What changes?"
- "Which US laws kick in at 50 and 100 employees, and have we passed them?"
- "We're hiring our first few people in California. Does anything switch on?"
- "Do our agency workers count towards the gender pay gap threshold?"
- "Check this headcount analysis before it goes to the board."

Wrong tool for the full list of everything that applies (use Compliance Obligations Register) or for the dates those duties fall due (use Compliance Calendar).

## Inputs

Ask once for anything missing. Defaults in brackets.

1. **Essential: where your staff work**: UK (England, Scotland and Wales; say if Northern Ireland), US (federal plus the states where you have employees), or both. [no default; ask]
2. **Essential:** headcount by legal employer and site, and for the US by state (and city where it has its own rules), with the date it was taken. Split it into full-time employees, part-time employees, irregular-hours or bank staff, agency workers and contractors. [no default; ask]
3. For the US, whether the count moved much during this calendar year or last, since several federal laws count over 20 weeks of the current or preceding year. [steady across both years]
4. Planned hiring, cuts, acquisitions or new states over the next [12] months. [none planned]
5. Figures that switch duties on by something other than headcount: UK annual pay bill and turnover; US federal contracts and, for California privacy law, annual revenue. [not given; those rows say which figure is needed]
6. Other companies under common ownership or control. [none]

Never ask for names, ID numbers or anyone's personal details. A count by group is all this needs.

## Steps

Numbers in square brackets in these steps and the Quality checks are defaults. Use the user's own figure if they give one; otherwise use the default without asking.

1. Read what the user has given, including any attached headcount report or earlier analysis. If they've given an existing threshold check, this is a check job: run the Quality checks on it, list every problem with where it sits and why it matters, then write a corrected version.
2. Ask for missing essentials in one message, five questions at most, showing the defaults. If they say "just draft it", use the defaults and list them as assumptions.
3. Read `rules/uk.md` if any staff work in the UK and `rules/us.md` if any work in the US. If staff are in both, read both and produce separate UK and US sections. Write each section in that country's spelling and terms: UK sections say organisation, holiday and National Insurance number; US sections say organization, PTO or vacation and Social Security number. If anyone works in Northern Ireland, mark the UK rows that may differ there "check nidirect and the Labour Relations Agency".
4. Check the headcount date first. If it's more than [three] months old, or misses the snapshot date or period a law uses, say so at the top and ask for a current count. If the user says go ahead anyway, mark every count taken from it "check".
5. Build the headcount table: by country, legal employer, site and US state, with each group in its own column. Keep the two countries apart: a UK duty counts the UK employer and a US duty counts the US employer.
6. For each threshold in the rules file, count the way that law counts and show the figure used. Settle four things for each row: the unit (legal employer, single establishment, site, state, or the whole company including staff in other states); who's in (part-time staff as one each or as a fraction, agency workers, contractors, staff on leave); the period (a snapshot date, 20 or more calendar weeks in the current or preceding calendar year, an average over the last year); and whether related companies count together. Where the rule differs from the plain headcount, say how in one line and mark it "check".
7. Give each row a status. **Passed:** the count is at or over the threshold; say what it triggers and whether the user's evidence shows the duty is in place. **Near:** the count is within [10%] below the threshold, or planned changes would cross it within [12] months; give the gap, the likely date and what to prepare. **Not yet:** say what count would switch it on.
8. Treat uncertain groups openly. Contractors, agency workers and bank or irregular-hours staff go in a Groups to confirm table, with how each law treats them and what would change if their status were decided differently. Never count or drop a group without saying why. Worker status is a decision for a person, with counsel where needed.
9. List duties set by something other than headcount (pay bill, turnover, revenue, federal contracts) in their own table, with the figure needed where the user hasn't given it.
10. Put thresholds that are expected but not yet law in an Expected list, with "date not set" where that's the case, and keep them out of the main table.
11. Run the Quality checks and fix what fails.
12. Present the check, then **Assumptions** and **Check before you use it**: the headcount date, every row marked "check", the status of each group to confirm, and the live source for each threshold.
13. Offer a .docx, then the Compliance Obligations Register to add the duties that have switched on, or the Compliance Calendar for their dates.

## Output format

**Headcount threshold check: [organisation]** · Headcount as at [date] · Prepared by [role], [date]

**1. Headcount** (one table per country)

| Legal employer | Site or state | Full-time | Part-time | Irregular-hours or bank | Agency workers | Contractors |
| --- | --- | --- | --- | --- | --- | --- |

**2. Thresholds: [UK or US]** (for the US, federal rows first, then one block per state)

| Threshold | Law and source | How it counts | Count used | Status | What it triggers | In place? |
| --- | --- | --- | --- | --- | --- | --- |
| [figure] | [law; source] | [unit; who's in; period] | [number] | [Passed / Near / Not yet] | [duty] | [evidence, or "not shown"] |

**3. Near thresholds:** | Threshold | Gap | Likely date | What to prepare | Owner (role) |

**4. Groups to confirm:** | Group | How each law treats it | What changes if the status differs |

**5. Set by something other than headcount:** | Duty | Measure | Figure given or needed |

**6. Expected (not yet law):** | Threshold | Expected when | Source |

Two pages at most, excluding the tables.

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `create_note` and `update_note`. Tool names may carry a
prefix. If there is no such connector, skip this section silently and work
exactly as the rest of this skill says.

**When:** after step 13, once the check, its assumptions and the "Check
before you use it" list have been shown and the user has answered the offer
of other formats. Skip it for a run on the fictional Quellbrook example.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the headcount threshold check. If there is one,
   offer to update it (`update_note`) instead of making a second one.
2. **Ask once, before the first write,** in two or three lines: that you can
   save the headcount threshold check as a note, its title, the space
   (`list_spaces`; suggest one, let the user pick), and who will be able to
   see it. A new note is private to the user unless the tool is told
   otherwise: say so, and offer to share it with the space if teammates
   should read it. If the user already answered the AgentTask question for
   this job earlier in this session, use that answer and don't ask again. If
   they say no, go on without AgentTask and don't ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the headcount threshold check as delivered, and the
   open questions or next steps; write "None" if there are none.
4. **Say what was saved,** with its link.

Never put secrets, keys or private customer data in a note, task or comment.
This step changes nothing else in this skill: it comes after the skill's own
result and does not replace any file or message the skill asks for. If a
call to AgentTask fails, say so in one line and carry on.

## Try it

`examples/quellbrook-uk-headcount-check.md` and `examples/quellbrook-us-headcount-check.md` are draft threshold checks from Quellbrook Foods, a fictional 700-person food maker with a factory and head office in Leicester, a distribution centre in Columbus, Ohio, an office in Chicago and remote sales staff in five US states. Each has problems planted in it. When the user says "try it", "show me" or "use the example", ask whether they want the UK or the US example unless they've already said, then read that file, run the check job and list every problem before writing the corrected version. The answers are in `sample-data/answer-key.md` in the pack's GitHub repo (https://github.com/JordzPope/claude-skills-hr-compliance), outside this skill, so the user can check your work. Use the example's facts only for this; never carry them into a draft of the user's own case.

## Quality checks

- Every threshold row gives the figure from the rules file, the law and its source, the unit it's counted at and the counting rule.
- The count used follows that law's own rule for unit, who's in and period; where the user's figures can't support it, the row says what's missing and is marked "check".
- The headcount is dated within [three] months, or at the law's own snapshot date, and stale figures are flagged at the top.
- Every Passed row says what it triggers and whether evidence shows it's in place; every Near row gives the gap and a likely date.
- Contractors, agency workers and bank or irregular-hours staff each appear under Groups to confirm, and none is counted or left out without a reason tied to the law.
- In the US, every state with an employee is checked against its own thresholds, counted the way that state counts (some count employees in every state).
- Expected thresholds sit only in the Expected list, with no in-force date.

## Guardrails

- The one rule for this pack: Claude drafts and checks the paperwork against the rules. A person confirms the law and makes every call about an employee. This check counts and compares; a person confirms each count, decides any worker's status and decides what the organisation does about each threshold.
- Personal data: counts by group are enough, so follow your organisation's AI policy and keep individual records out of the chat. Never paste passports, visas, National Insurance or Social Security numbers, medical information or bank details. In the UK, staff data falls under UK GDPR and the Data Protection Act 2018; in the US, state privacy laws such as the CCPA cover California employees.
- Fairness: apply each counting rule the same way to every group, whatever their contract, hours or site. Use this check to prepare for duties as you grow. It never recommends changing anyone's contract, hours or status to stay under a threshold. In the UK the Equality Act 2010 applies; in the US, Title VII and the anti-discrimination provision of the Immigration and Nationality Act, which forbids treating people differently in work eligibility checks because of citizenship or national origin.
- Law: UK thresholds come from GOV.UK, legislation.gov.uk, Acas, HMRC, the Home Office, HSE and the EHRC; US thresholds from the DOL, EEOC, USCIS, IRS, NLRB, OSHA and each state's labor department or civil rights agency. The rules files are current to November 2026, so check the current version at the source. This is a draft analysis, never legal advice; take advice from employment counsel on anything contentious, especially counting rules marked "check".
- No invented facts: headcounts, dates, plans and evidence come from the user or stay as placeholders, and every threshold comes from the rules files or is marked "check".
