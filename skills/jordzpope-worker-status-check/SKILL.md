---
name: worker-status-check
description: Tests one engagement against the employment status rules and records the facts, the reasoning and who decides, or checks a status decision someone has already written. UK: employee, worker or self-employed, the IR35 off-payroll rules, HMRC's CEST tool and the status determination statement. US: the federal FLSA test as it stands in 2026, the IRS common-law test and state tests such as California's ABC test. Use when an HR manager, HR adviser, people operations lead or finance partner asks whether a contractor is really an employee, for an employment status check, an IR35 assessment or status determination statement, a worker classification review, a 1099 contractor check or a misclassification risk review, or to check a contractor decision before it's signed off.
---

> Modified by AgentTask on 2026-12-31: an optional AgentTask step was added. See AGENTTASK-CHANGES.md.

# Worker Status Check

Produces a status record for one engagement: how the work is really done, each legal test applied to those facts, a recommendation for each test, and a decision block for the person who decides. Or checks a status decision someone else has written. It puts the reasoning on paper before HMRC, a tribunal, the Department of Labor or a state agency asks for it.

**Data rule, before anything else:** never put real employees' names or identifying data into the chat: no names, employee or payroll numbers, National Insurance or Social Security numbers, passport, visa or share code details, tax references, dates of birth, home addresses, contact or bank details, and no health information. Replace people with made-up labels (A, B, C) and work from roles, counts, dates and document titles. If any of this appears in what the user shares, don't repeat it or work from it: say so plainly, ask them to remove it (start a new chat if their tool can't delete it), and carry on with labels.

## When to use

- "We've had an IT contractor through their own limited company for three years. Are they inside IR35?"
- "Are our merchandisers really independent contractors? They're paid per visit on a 1099."
- "Write the status determination statement for this contractor."
- "Check this classification review before the CFO signs it."
- "A contractor's been asked to manage two of our staff. Does that change their status?"

Wrong tool for a decision about a named person, or for checking pay once status is settled (use Minimum Wage Check). Once an engagement turns out to be employment, use Offer and Contract Check for the paperwork.

## Inputs

Ask once for anything missing. Defaults in brackets.

1. **Essential: where your staff work:** UK (England, Scotland and Wales; say if Northern Ireland), US (federal plus the states where you have employees), or both. For this skill, say where the work in question is done; in the US, the state. [no default; ask]
2. **Essential:** the engagement, by role or reference: what the work is, where, since when, and how the person is engaged and paid (UK: directly, through their own limited company, an agency or an umbrella company; US: directly on a 1099, or through a staffing firm). [ask]
3. How the work is done in practice. If it isn't given, ask the fact questions in step 4. [ask]
4. Documents: the contract or statement of work, a CEST printout, an earlier review or questionnaire. [none]
5. Who decides, and when it's reviewed. [the HR manager with the budget holder; review on renewal, when the work changes, and at least every 12 months]

Never ask for the person's name, National Insurance number, Unique Taxpayer Reference, Social Security number, taxpayer ID, bank details or health. Use a role or a reference such as "Contractor IT-2". If the user includes any of these, use the reference and say you've done so.

## Steps

1. Read what the user has given, including any contract, CEST printout or earlier review. If they've given a status decision or review someone has already written, this is a check job: run the Quality checks on it, list every problem with where it sits and why it matters, then write a corrected record.
2. Ask for missing essentials in one message, five questions at most, showing the defaults. If they say "just draft it", use the defaults and list the assumptions.
3. Read `rules/uk.md` for work done in the UK and `rules/us.md` for work done in the US. If the user has engagements in both, read both and write a separate UK record and US record. Write each in that country's spelling and terms (UK: organisation, employee, worker, self-employed, IR35, National Insurance number; US: organization, employee, independent contractor, 1099, Social Security number). If today is more than six months after the date at the top of a rules file, say so at the top of the record. For Northern Ireland, note that employment status law there is in separate legislation and point to nidirect; the off-payroll rules apply across the UK.
4. Set out the facts of how the work is done. Where the contract says one thing and practice another, record both and use practice. Cover:
   - who decides what is done, how, when and where, and who checks the work;
   - whether the person can send someone else, who must approve, and whether it has ever happened;
   - whose equipment is used and whose money is at risk; how they're paid (by the hour or day, per item, a fixed price) and whether they can make or lose money by how they run the work;
   - whether they work for others, how long the engagement has lasted, and whether it keeps being renewed;
   - how far they're part of the organisation (rotas, line management, appraisals, an email address, staff events);
   - whether the work is part of the organisation's usual business.
5. Apply every test that applies, factor by factor, quoting the facts each time.
   - **UK employment status:** employee, worker or self-employed, using the tests in the rules file.
   - **UK off-payroll rules (IR35):** only where the person works through their own intermediary. Decide first whether the organisation is a small client under the size test in the rules file. Medium or large: the organisation decides and must issue a status determination statement. Small: the intermediary decides.
   - **CEST:** record the answers given and compare each with the facts in step 4. A result built on answers that don't match the facts can't be relied on: flag it, and re-run CEST on the true facts.
   - **US federal FLSA:** the economic reality test as it stands on the date of the check, as the rules file sets out (the 2024 rule, the Wage and Hour Division's May 2025 enforcement position and the February 2026 proposal; check whether a final rule has come in).
   - **US IRS:** behavioural control, financial control and the relationship of the parties.
   - **US state:** the test in each state where the work is done, for wages, unemployment insurance and workers' compensation, including California's ABC test for work done in California. For a state the rules file doesn't cover, say its test must be checked and name the state labour department.
6. Give a recommendation for each test with a confidence: **clear**, **leaning** or **borderline**. Where the tests point different ways, say so. Anything borderline goes to employment counsel before anyone decides.
7. Record, and give little or no weight to: the contract's label, a signed acknowledgment, the person's wish to be self-employed, a limited company, invoicing, a 1099, and a substitution clause that needs approval or has never been used. Say in one line why each carries little weight.
8. Leave the decision to a person. Write a decision block for their role, the date, the outcome, their reasons if they depart from the recommendation, and the next review date. A score, a tool or this record is never the decision.
9. UK, off-payroll rules, medium or large client: draft the status determination statement with the conclusion and the reasons, addressed to the worker and to the party the organisation contracts with (the agency, or the worker's own company), and set out the disagreement process and the 45-day response.
10. List what follows if the outcome changes how the person is treated. UK: payroll, holiday, pension, a written statement, a right to work check, the fee-payer's deductions. US: payroll and withholding, overtime, a Form I-9, benefits eligibility, state notices, and a look-back at past pay with counsel.
11. Run the Quality checks and fix what fails.
12. Present the record, then **Assumptions** and **Check before you use it**: that the facts match what really happens (ask the manager and, where appropriate, the person), the current tests in the rules file, any state test the rules file doesn't cover, and whether counsel should see it.
13. Offer a .docx, the status determination statement as a letter, or the Offer and Contract Check skill if the engagement becomes employment.

## Output format

**Worker status record: [engagement reference], [UK / US: state], prepared [date]**

1. **Engagement:** role or reference, the work, place or state, start date, how engaged and paid, documents seen.
2. **Facts**

   | Area | Contract says | What happens in practice | Points towards |
   | --- | --- | --- | --- |

3. **Tests applied:** one table per test (UK: employment status, then the off-payroll rules with each CEST answer checked against the facts; US: FLSA, IRS, then each state test).

   | Factor | Facts relied on | Points towards |
   | --- | --- | --- |

4. **Recommendation:** per test, the result and the confidence; where tests disagree; whether counsel should review.
5. **Decision** (for a person to complete): decided by [role]; date [date]; outcome [ ]; reasons if different from the recommendation [ ]; next review [date].
6. **Status determination statement** (UK, off-payroll rules, medium or large client only): to [the worker] and [the agency or the worker's company]; conclusion; reasons; how to disagree; response within 45 days.
7. **If the outcome changes treatment:** action, owner, date.
8. **Assumptions** and **Check before you use it.**

Three pages at most.

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `create_note` and `update_note`. Tool names may carry a
prefix. If there is no such connector, skip this section silently and work
exactly as the rest of this skill says.

**When:** once the status record (or the corrected version, in a check job)
has been presented with the Assumptions and Check before you use it lists
(step 12), and after the follow-up offer in step 13. The record holds a
recommendation, and the decision block stays for the named person to
complete. Skip it for the Try it example.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the worker status record. If there is one,
   offer to update it (`update_note`) instead of making a second one.
2. **Ask once, before the first write,** in two or three lines: that you can
   save the worker status record as a note, its title, the space
   (`list_spaces`; suggest one, let the user pick), and who will be able to
   see it. A new note is private to the user unless the tool is told
   otherwise: say so. If the user already answered the AgentTask question
   for this job earlier in this session, use that answer and don't ask
   again. If they say no, go on without AgentTask and don't ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the worker status record as delivered, and the open
   questions or next steps; write "None" if there are none.
4. **Say what was saved,** with its link.

Never put secrets, keys or private customer data in a note, task or comment.
This skill's results can hold personal, legal or financial details. Keep the
note private, and say so in your question. This step changes nothing else in
this skill: it comes after the skill's own result and does not replace any
file or message the skill asks for. If a call to AgentTask fails, say so in
one line and carry on.

## Try it

There are two fictional status reviews from Quellbrook Foods, a 700-person food maker with sites in the UK and the US, each with problems planted in it: `examples/quellbrook-uk-it-contractor-status.md` (an IT contractor working through their own limited company) and `examples/quellbrook-us-merchandiser-status.md` (an in-store merchandiser paid per visit). When the user says "try it", "show me" or "use the example", ask whether they want the UK or the US example unless they've already said, then read that file, run the check job on it and list every problem you find before writing the corrected record. The answers are in `sample-data/answer-key.md` in the pack's GitHub repo (https://github.com/JordzPope/claude-skills-hr-compliance), outside this skill, so the user can check your work. Use the example's facts only for this; never carry them into a draft of the user's own case.

## Quality checks

- The record covers one engagement by role or reference, with no name, tax number, ID number or bank detail anywhere.
- Every test that applies has been applied: UK employment status, plus the off-payroll rules when there's an intermediary; US FLSA, IRS and the test of each state where the work is done.
- Every factor quotes the facts of how the work is done, and where contract and practice differ, both are recorded and practice is used.
- No conclusion rests on a label, a signed acknowledgment, the person's preference, a limited company, invoicing, a 1099, or a substitution clause that needs approval or has never been used.
- Any CEST or questionnaire answers are recorded and each is compared with the facts; a mismatch is flagged and that result set aside.
- A person decides: the record names the deciding role, the date and a review date, and no score or tool is recorded as the decision.
- UK, off-payroll rules, medium or large client: the status determination statement gives reasons, goes to the worker and to the party the organisation contracts with, and states the disagreement process.

## Guardrails

- The one rule for this pack: Claude drafts and checks the paperwork against the rules. A person confirms the law and makes every call about an employee. This record sets out the facts and the tests. The person named in the decision block decides the status, and employment counsel advises on anything borderline.
- Personal data: one engagement, by role or reference. Never paste passports, visas, National Insurance numbers, Unique Taxpayer References, Social Security numbers, medical information or bank details. Status records hold pay and tax arrangements, which are personal data under UK GDPR and the Data Protection Act 2018; in the US, state privacy laws apply, including the CCPA for California workers. Follow your organisation's AI policy.
- Fairness: apply the same tests in the same way to every engagement of the same kind, and keep protected characteristics out of the facts and the outcome. In the UK, the Equality Act 2010 protects workers and some self-employed people as well as employees. In the US, Title VII applies to employees, and if a contractor becomes an employee, the Form I-9 is completed exactly as for any hire, under the anti-discrimination provision of the Immigration and Nationality Act.
- Law: UK: the Employment Rights Act 1996 (section 230), GOV.UK guidance on employment status, Acas, and HMRC's Employment Status Manual, CEST and off-payroll guidance. US: the DOL Wage and Hour Division, the IRS (Publication 15-A and Form SS-8), the NLRB, and the labor department and law of each state where the work is done. Check the current versions. This is a draft, never legal advice; take advice from employment counsel on anything borderline or contentious.
- No invented facts: how the work is done, dates, pay and contract terms come from the user or stay as placeholders. Where a fact is missing, say which test it affects.
