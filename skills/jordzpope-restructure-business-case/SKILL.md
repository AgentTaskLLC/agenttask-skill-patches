---
name: restructure-business-case
description: Drafts or checks a business case for a restructure in a UK organisation, with the case for change, options considered, roles affected by site, one-off costs, savings and payback, a risk register, the collective or individual consultation route and a dated timeline, with the Employment Rights Act 2025 changes built in. Use when an HR business partner or leader asks for a restructure business case, a case for change, a reorganisation or redundancy proposal, a board paper on a restructure, whether collective consultation or an HR1 applies, or wants an existing restructure paper checked before it goes to leadership.
---

> Modified by AgentTask on 2026-12-31: an optional AgentTask step was added. See AGENTTASK-CHANGES.md.

# Restructure Business Case

Produces the paper a leadership team signs off before a restructure starts: why change, what it costs and saves, which roles are affected at which site, the risks, the consultation route the law requires and a dated timeline. Or checks a case someone has already written, including the legal figures that changed in 2026 and change again in January 2027.

## When to use

- "We're merging transport planning into one hub. Write the business case for the board."
- "I need a case for change for the finance restructure, with costs and a timeline."
- "Check this restructure paper before it goes to the exec on Thursday."
- "Does this need collective consultation, and does our timeline work?"
- "Leadership picked option B. Turn it into a proper business case."

Wrong tool for choosing between structures (use Org Design Options first), for the detailed consultation timetable and letters (use Consultation Plan), or for choosing who is made redundant, which people decide using fair criteria applied to everyone in the pool.

## Inputs

Ask once for anything missing. Defaults in brackets.

1. **Essential:** what's proposed and why: the problem, the proposed structure and when the leader wants it live.
2. **Essential:** roles affected, as roles and headcounts by site, today and proposed, plus any other proposed redundancies at the same sites within 90 days of these. [no other proposals; Claude asks once to confirm]
3. The costs you have: pay and on-costs today and proposed, payroll's redundancy pay estimate, one-off costs. [placeholders]
4. Contract and union facts: notice periods, place-of-work and mobility clauses, which grades a recognised union covers. [placeholders, each flagged]
5. Who the paper is for and how long it should be. [the leadership team; four pages plus appendices]

Never ask for names, ages, individual service dates, health, pregnancy or family leave details. Costs and service come from payroll as totals or bands. If someone in an affected group is absent or on family leave, the process must include them; plan for that without identifying anyone.

## Steps

1. Read everything given, including attached org charts, cost sheets or an existing paper. If it's an existing business case, this is a check job: run the Quality checks on it, list each problem with where it sits and why it matters, then write a corrected version.
2. Ask for missing essentials in one message, five questions at most, with the defaults shown. If the user says "just draft it", use the defaults and list them as assumptions.
3. Write the case for change: the problem in the numbers the leadership team already tracks (from the user), what happens if nothing changes, and the goal with a measure. List the options considered, including doing nothing, with a line on why each was or wasn't taken forward.
4. Build the roles affected table by role and site, counting people: one post that disappears can put several people at risk. Put every group in one category: no change, changed role, relocation, change to terms, or at risk of redundancy.
5. Run the collective consultation test for each establishment (usually each site):
   - Count everyone the organisation proposes to dismiss as redundant there within any 90-day period: volunteers, people who would be dismissed if they refused a move or new terms, and people in any other proposal at the same site in the same 90 days, whichever project it belongs to.
   - 20 to 99 at one establishment: consult the appropriate representatives (the recognised union for the grades it covers, elected representatives for the rest) in good time and at least 30 days before the first dismissal takes effect. 100 or more: at least 45 days.
   - Send the HR1 form to the Insolvency Service's Redundancy Payments Service before consultation starts, and at least 30 days (20 to 99) or 45 days (100 or more) before the first dismissal takes effect. Failing to send it is a criminal offence.
   - Failing to consult can cost a protective award of up to 180 days' gross pay per affected employee (doubled from 90 days in April 2026).
   - A reform of the threshold is expected in 2027, date not confirmed. Check GOV.UK.
   - Below the threshold, each person still needs individual consultation for a fair redundancy.
6. Check every date against the Employment Rights Act 2025:
   - For dismissals that take effect on or after 1 January 2027, unfair dismissal protection starts after six months' service and the compensatory award has no cap. Never rate legal risk on the old two-year rule.
   - If anyone would be dismissed for refusing a change to pay, hours, pensions, leave or similar terms, that dismissal is automatically unfair from January 2027 unless the organisation faces severe financial difficulty with no reasonable alternative. Flag it, recommend legal advice and point to the Contract Change Proposal skill.
   - Most tribunal time limits rose to six months on 1 October 2026, so claims can arrive later than they used to.
7. Cost it. One-off: redundancy pay (statutory plus any enhancement), pay in lieu of notice, relocation, recruitment, fit-out or systems, backfill during the change. Running: cost today against cost proposed, and the annual saving. Payback in months is the total one-off cost divided by the annual saving, times 12. Recalculate every total yourself and show the payback sum.
8. Write the risk register. Cover legal risk (consultation, unfair dismissal, changes to terms, discrimination), service during the move, losing key skills, morale of the people who stay, union relations and the timeline slipping. Rate each on the facts given, with a mitigation and an owner role.
9. Build the dated timeline from approval to go-live: HR1 if needed, consultation start and close, decisions by the managers hearing each case, notices, appeals, leaving dates, go-live. Start consultation at least 30 days (20 to 99 dismissals) or 45 days (100 or more) before the first dismissal takes effect, and issue no notice before consultation closes. Unknown dates and notice periods stay as placeholders.
10. Write the whole paper as a proposal. List what's open to change in consultation: numbers, the selection pool and criteria, timing, alternatives to redundancy, redeployment and support. Add an equality impact check by the people team on its own anonymised data, and note that anyone pregnant or on maternity, adoption or shared parental leave has priority for suitable alternative vacancies.
11. Run the Quality checks and fix what fails.
12. Present the case, then **Assumptions** and **Check before you use it** (headcount per establishment, other proposals at the same sites, notice periods and mobility clauses, union coverage, payroll's figures, the current GOV.UK position on every 2027 date).
13. Offer a .docx, a one-page board summary, or the next skills in the pack: Change Impact Assessment, Consultation Plan and Contract Change Proposal.

## Output format

Use the template in `templates/restructure-business-case.md`. Four pages at most before appendices, with tables wherever the reader needs to compare figures.

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `create_note` and `update_note`. Tool names may carry a
prefix. If there is no such connector, skip this section silently and work
exactly as the rest of this skill says.

**When:** once the business case (or the corrected version, in a check job)
has been presented with the Assumptions and Check before you use it lists
(step 12), and after the follow-up offer in step 13. It is a proposal, not
an approved change. Skip it for the Try it example.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the restructure business case. If there is one,
   offer to update it (`update_note`) instead of making a second one.
2. **Ask once, before the first write,** in two or three lines: that you can
   save the restructure business case as a note, its title, the space
   (`list_spaces`; suggest one, let the user pick), and who will be able to
   see it. A new note is private to the user unless the tool is told
   otherwise: say so. If the user already answered the AgentTask question
   for this job earlier in this session, use that answer and don't ask
   again. If they say no, go on without AgentTask and don't ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the restructure business case as delivered, and the
   open questions or next steps; write "None" if there are none.
4. **Say what was saved,** with its link.

Never put secrets, keys or private customer data in a note, task or comment.
This skill's results can hold personal, legal or financial details. Keep the
note private, and say so in your question. This step changes nothing else in
this skill: it comes after the skill's own result and does not replace any
file or message the skill asks for. If a call to AgentTask fails, say so in
one line and carry on.

## Try it

`examples/larkspur-hub-business-case.md` is a draft business case from Larkspur Freight, a fictional 600-person logistics firm, for merging transport planning from three depots into one hub at Coventry. When the user says "try it", "show me" or "use the example", read that file, run the check job on it and list every problem you find before writing a corrected version. The answers are in `sample-data/answer-key.md` in the pack's GitHub repo (github.com/JordzPope/claude-skills-hr-business-partners), outside this skill, so the user can check your work. Use the example's facts only for this; never carry them into a draft of the user's own case.

## Quality checks

- The collective consultation test is shown for each establishment, counting people (volunteers, anyone who would be dismissed for refusing a move or new terms, and other proposals at that site within 90 days), with the minimum period and the HR1 date wherever it's triggered.
- Every legal figure is current: 30 or 45 days, a protective award of up to 180 days' pay, and for dismissals from 1 January 2027 a six-month qualifying period with no compensatory cap, each marked "check GOV.UK".
- No plan dismisses anyone, on or after January 2027, for refusing a change to pay, hours or similar terms without the severe financial difficulty test flagged for legal advice.
- Every total, the annual saving and the payback period recalculate correctly from the figures above them.
- The timeline starts consultation at least 30 or 45 days before the first dismissal takes effect and issues no notice before consultation closes.
- The paper reads as a proposal: no outcome for any person is stated as decided, and the "open in consultation" list is filled in.
- Roles and totals only: no names, and nothing about any individual's age, health, pregnancy, family leave or other protected characteristic.

## Guardrails

- The one rule for this pack: "Claude drafts and checks the paperwork. A person hears the employee out and makes every decision about them." This business case is a proposal. Managers make each decision about an employee after consultation has heard that person out, and every redundancy, relocation or change to terms stays open until then.
- Personal data: roles, totals and bands. Ask payroll for the redundancy estimate as one figure, and follow your organisation's AI policy before pasting cost sheets into the chat.
- Fairness: apply the same rules to every site and group. Never guess the make-up of a group or who might volunteer. Selection criteria, when they come, are objective, apply to everyone in the pool and are discussed in consultation.
- Law: this draws on the Trade Union and Labour Relations (Consolidation) Act 1992 for collective consultation and the HR1, the Employment Rights Act 1996, the Employment Rights Act 2025, and Acas guidance on redundancy and collective consultation. The 2027 dates still depend on secondary legislation, so check the current position on GOV.UK before the paper goes out. This is a draft, never legal advice; take advice whenever a site is close to 20 or terms are changing.
- No invented facts: costs, headcounts, notice periods and dates come from the user or stay as placeholders.
