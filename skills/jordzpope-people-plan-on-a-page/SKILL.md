---
name: people-plan-on-a-page
description: Drafts or checks a one-page people plan for a business area for the year, with three to five people priorities each tied to a business target, SMART measures with baselines, one accountable owner per priority, actions by quarter, a calendar of business events and UK employment law dates, and the risks and dependencies. Use when a UK HR business partner asks for a people plan, a people plan on a page, an annual HR plan for a department or client group, a workforce plan aligned to the business plan, people priorities for next year, or wants a draft people plan checked before the leadership team signs it off.
---

> Modified by AgentTask on 2026-12-31: an optional AgentTask step was added. See AGENTTASK-CHANGES.md.

# People Plan on a Page

Produces the year's people priorities for one business area on a single page, each tied to a target the leadership team already owns, with a measure, an owner and a quarter for every action. Or checks a plan someone has drafted. It turns a list of HR activity into a plan the business can track and the leader will sign.

## When to use

- "Help me write a people plan for the Northampton depot for 2027."
- "The ops director wants our people priorities on one page, linked to the operating plan."
- "Turn these workshop notes into a people plan on a page."
- "Check this people plan before it goes to the leadership team."
- "What should the HR priorities be for transport planning next year?"

Wrong tool for a company-wide people strategy, or for reporting progress during the year (use Quarterly People Update).

## Inputs

Ask once for anything missing. Defaults in brackets.

1. **Essential:** the business area and its targets for the year, with their measures (operating plan, scorecard or the leader's goals).
2. **Essential:** the evidence on people: a Workforce Data Readout, engagement survey results, known issues. [the points you paste; a priority with no evidence behind it gets flagged]
3. Planned changes and business events: restructures, system go-lives, relocations, peak season. [none known]
4. The plan year and its quarters. [January to December, calendar quarters]
5. HR capacity and budget. [no new budget; the HR business partner and the existing people team]

Never ask for names or for any one person's performance, health or absence details. The plan works with groups and roles.

## Steps

1. Read what the user has given, including attachments. If they've given a people plan, HR plan or list of priorities, this is a check job: run the Quality checks on it, list each problem with where it sits and why it matters, then write a corrected plan.
2. Ask for missing essentials in one message, five questions at most, with the defaults shown. If the user says "just draft it", use the defaults and list them as assumptions.
3. List the area's business targets, three to five, each with its measure, baseline and date. These are the leader's targets; the people plan exists to help hit them.
4. For each target, ask what has to be true about people for it to happen: enough people on the right shifts, the skills and licences the work needs, people staying, attendance, leaders who can lead the change, and steady relations with any recognised union. Use the evidence from Input 2 and mark anything you're inferring.
5. Choose three to five people priorities. Each must trace to at least one target. Anything that doesn't goes under "Not this year" with a reason, so the leader can see what was considered.
6. Write each priority as a SMART outcome: a specific group, a measure with its baseline and target, and a date. Name one accountable owner by role, RACI-style: the line leader who controls the outcome is accountable, and HR is listed as support. HR is accountable only for processes HR runs itself, such as a policy update or recruitment administration. Add two to four actions, each placed in a quarter.
7. Build the calendar quarter by quarter: business events, the plan's actions and the legal dates that touch the area. Check the order of work: training before a go-live, consultation before a change takes effect, policy and process updates before a legal date. Flag any quarter where the same group faces more than one major change. Legal dates as of October 2026, from the Employment Rights Act 2025 timeline (check GOV.UK, because dates move with secondary legislation):
   - 30 October 2026: duty to take all reasonable steps to prevent sexual harassment, including by third parties.
   - 1 January 2027: the unfair dismissal qualifying period falls from two years to six months, so probation reviews before six months' service carry more weight.
   - January 2027: dismissal for refusing a change to core terms such as pay or hours becomes automatically unfair, except in severe financial difficulty. Plan any change to shift patterns or pay by agreement.
   - April 2027: bereavement leave.
   - Any restructure: 20 or more proposed redundancies at one establishment within 90 days means at least 30 days' collective consultation (45 days for 100 or more) and an HR1 form. Reform of the threshold is expected in 2027.
8. Where a union is recognised, add the consultation or negotiation step for any change to terms, and place it in the calendar ahead of the change.
9. List the risks and dependencies (budget, IT, finance, union agreement, the local labour market), each with a mitigation and an owner.
10. Say how progress will be tracked: the measures that will go into the Quarterly People Update.
11. Run the Quality checks below and fix what fails before showing anything.
12. Present the plan, then a short **Assumptions** list and a **Check before you use it** list: the targets and baselines, that each owner has agreed to own their priority, the go-live and legal dates, and the budget.
13. Offer a .docx, a short version for managers, or the Quarterly People Update skill to report against the plan.

## Output format

**People plan on a page: [area], [year]**
Accountable: [leader role]. HR partner: [role]. Agreed on [date]. Reviewed each quarter.

**Business targets this plan supports**

| # | Target | Measure | Baseline | Target and date |
| --- | --- | --- | --- | --- |

**People priorities** (three to five)

| # | Priority (SMART outcome) | Supports target | Measure: baseline to target, by date | Accountable owner | HR support | Actions (quarter) |
| --- | --- | --- | --- | --- | --- | --- |

**Calendar**

| Quarter | Business events | Legal dates | Plan actions | Change load on the same group |
| --- | --- | --- | --- | --- |

**Risks and dependencies**

| Risk or dependency | Mitigation | Owner |
| --- | --- | --- |

**Not this year**: [items considered and parked, one line each with the reason]

**Tracking**: [the measures reported in the Quarterly People Update]

One page. Keep each table cell to a line or two.

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `list_task_groups`, `create_note`, `create_task`,
`create_subtask` and `link_entities`. Tool names may carry a prefix. If
there is no such connector, skip this section silently and work exactly as
the rest of this skill says.

**When:** once the people plan (or the corrected version, in a check job)
has been presented with the Assumptions and Check before you use it lists
(step 12), and after the follow-up offer in step 13. Skip it for the Try it
example.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the people plan and for a task about the same
   work. If either exists, show it and offer to update or reuse it.
2. **Ask once, for both, before the first write,** in two or three lines:
   that you can save the people plan as a note and create one task with one
   subtask for each of the planned actions, linked to the note; the space
   and group (`list_spaces`, `list_task_groups`; suggest one, let the user
   pick); and who will be able to see the note. A new note is private to the
   user unless the tool is told otherwise: say so. The user may take one
   part and drop the other. If they already answered the AgentTask question
   for this job earlier in this session, use that answer and don't ask
   again. If they say no, go on without AgentTask and don't ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the people plan as delivered, and the open questions
   or next steps; write "None" if there are none.
4. **Create the task** (`create_task`, then `create_subtask` for each of the
   planned actions, in the order and with the titles used in the people
   plan), with one sentence on the goal in its description, and link the
   note to it (`link_entities`). When reusing a task, add only the subtasks
   it lacks. If the note is private and the task is not, say so: teammates
   who open the task cannot read the note.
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

`examples/larkspur-northampton-people-plan.md` is a draft 2027 people plan for the Northampton depot of Larkspur Freight, a fictional 600-person logistics firm, with problems planted in it. When the user says "try it", "show me" or "use the example", read that file, run the check job on it and list every problem you find before rewriting the plan. The answers are in `sample-data/answer-key.md` in the pack's GitHub repo (github.com/JordzPope/claude-skills-hr-business-partners), outside this skill, so the user can check your work. Use the example's facts only for this; never carry them into a draft of the user's own case.

## Quality checks

- Every priority names the business target it supports, and every target has at least one priority or a note saying why it has none.
- Every priority has a measure with a baseline, a target and a date.
- Every priority has one accountable owner, named by role, who controls the outcome; HR is accountable only for processes HR runs.
- The plan has three to five priorities.
- Every action sits in a quarter that fits the calendar: training before the go-live, consultation before the change, process updates before the legal date.
- Every legal date matches the list in step 7 and carries a reminder to check GOV.UK.
- No priority targets named people or a group defined by a protected characteristic.

## Guardrails

- The one rule for this pack: Claude drafts and checks the paperwork. A person hears the employee out and makes every decision about them. The plan sets priorities for groups and roles. Any action that changes someone's job, shift or terms starts with consultation, and the decision about each person is made by a manager after hearing them out.
- Personal data: work with groups and roles. Follow your organisation's AI policy before pasting survey results or exports, and leave out any one person's performance, absence or health details.
- Fairness: any priority touching pay, shift patterns, promotion or redundancy applies the same criteria to everyone in scope. Check whether a change to shifts or hours falls harder on carers, disabled people or part-time workers, record an equality impact assessment if your organisation uses one, and check the wording for biased phrases such as "young, energetic team".
- Law: the dates in step 7 come from the Employment Rights Act 2025 timeline as it stood in October 2026. Check the current position on GOV.UK, and Acas guidance on consultation and on changing employment contracts. This is a draft plan, never legal advice.
- No invented facts: targets, baselines, budgets and dates come from the user or stay as [placeholders].
