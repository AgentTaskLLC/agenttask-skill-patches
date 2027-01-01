---
name: quarterly-people-update
description: Drafts or checks the quarterly people update an HR business partner gives a leadership team, with a three-line summary, a scorecard of the people measures the team tracks against target with RAG status, what moved and why, progress on the people plan, casework as counts only, risks, decisions needed and the quarter ahead including UK employment law dates. Use when an HRBP asks for a quarterly people report, an HR update for the leadership team or board pack, a people dashboard commentary, the people section of a quarterly business review, HR metrics for the quarter, or wants a draft quarterly update checked before it's sent.
---

> Modified by AgentTask on 2026-12-31: an optional AgentTask step was added. See AGENTTASK-CHANGES.md.

# Quarterly People Update

Produces the update a leadership team reads each quarter: the people measures they track, against target, with the reasons behind the moves and the decisions HR needs from them. Or checks an update before it goes out. It turns a quarter of data and notes into two pages the team can act on in the meeting.

## When to use

- "Write the Q3 people update for the operations leadership team."
- "Turn this readout and my notes into the quarterly HR report for the board pack."
- "The directors only read the first page. Help me get the people numbers on it."
- "Check this quarterly update before I send it."

Wrong tool for working out what the raw data means (use Workforce Data Readout first) or for setting the year's priorities (use People Plan on a Page).

## Inputs

Ask once for anything missing. Defaults in brackets.

1. **Essential:** this quarter's figures for the measures the leadership team tracks, plus last quarter's update or scorecard so the measures and definitions match. [the measures in last quarter's update]
2. **Essential:** the targets and the RAG rules. [Green: at or better than target. Amber: worse than target by 10% or less. Red: worse than target by more than 10%.]
3. Progress on the people plan priorities. [from your notes; anything missing shows as a placeholder]
4. Casework counts by type and stage: disciplinary, grievance, capability, formal absence, appeals. [counts only]
5. Decisions the leadership team needs to make, and the quarter ahead: business events and legal dates. [none]

Never ask for case details, names, health information or protected characteristics. A leadership update needs counts and themes.

## Steps

1. Read what the user has given, including attachments. If they've given a draft update, report or slide, this is a check job: run the Quality checks on it, recalculating every figure, list each problem with where it sits and why it matters, then write a corrected update.
2. Ask for missing essentials in one message, five questions at most, with the defaults shown. If the user says "just draft it", use the defaults and list them as assumptions.
3. Build the scorecard with the same measures and definitions as last quarter. If a definition has changed (agency workers now counted, a new absence formula), restate last quarter on the new basis or say plainly that the two quarters don't compare.
4. Recalculate every change. For money and counts, use the percentage change: (this quarter minus last quarter) ÷ last quarter × 100. For rates, give the change in percentage points (absence from 4.8% to 4.5% is down 0.3 points). Label which one each figure is.
5. Apply the RAG rules exactly as stated, measure by measure, and print the rules under the table. For measures where lower is better (turnover, absence, agency spend), "worse than target" means above it. Keep every status where the rules put it; if the leadership team wants a different status, they change the rule and the update says so.
6. Explain what moved. For each measure that changed status or moved noticeably, write one or two lines on why, from the user's evidence. Where the cause isn't known yet, write it as a question being tested and say when the answer is due.
7. Report the people plan priorities against their own measures, each with its owner, status and next step.
8. Report casework as counts by type: opened, closed, open at quarter end, and how many have run longer than the policy timescale. Leave out case details, any site or team breakdown that would identify someone in a small group, interim steps taken in a live case, and any mention of health or protected characteristics. Report a theme only where three or more cases share it.
9. Write the decisions needed. Each one states the decision, two or three options, the cost or impact of each, a recommendation and the date the team must decide by. Any change to pay or terms for grades covered by a recognised union notes the consultation or bargaining step it needs.
10. Write the quarter ahead: business events, plan actions and the legal dates that land in it. As of October 2026, from the Employment Rights Act 2025 timeline (check GOV.UK): most tribunal time limits rose from three to six months on 1 October 2026; the duty to take all reasonable steps to prevent sexual harassment starts on 30 October 2026; the unfair dismissal qualifying period falls to six months on 1 January 2027; the fire and rehire restrictions start in January 2027; bereavement leave arrives in April 2027.
11. Write the summary last: three lines at most, opening with the biggest risk, then what's going well, then the decision needed.
12. Run the Quality checks below and fix what fails before showing anything.
13. Present the update, then a short **Assumptions** list and a **Check before you use it** list: the figures and targets, the RAG rules, and that each owner has seen their status before the meeting.
14. Offer a .docx, a one-slide version, or the Workforce Data Readout skill for a closer look at any measure.

## Output format

**People update: [area], [quarter]**
For: [leadership team]. Prepared by [HRBP role] on [date].

**Summary**: [three lines at most: the biggest risk, what's going well, the decision needed]

**Scorecard**

| Measure | Definition | Last quarter | This quarter | Change | Target | Status |
| --- | --- | --- | --- | --- | --- | --- |

Status rules: Green [rule]. Amber [rule]. Red [rule].

**What moved and why**: [one or two lines per measure that changed status or moved noticeably]

**People plan progress**

| Priority | Owner | Measure: now and target | Status | Next step |
| --- | --- | --- | --- | --- |

**Casework** (counts only)

| Type | Opened | Closed | Open at quarter end | Open longer than [policy timescale] |
| --- | --- | --- | --- | --- |

**Risks and actions**

| Risk | Likelihood | Impact | Action | Owner | By |
| --- | --- | --- | --- | --- | --- |

**Decisions needed**

| Decision | Options | Cost or impact of each | Recommendation | Needed by |
| --- | --- | --- | --- | --- |

**Next quarter**: [business events, plan actions, legal dates]

Two pages at most.

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `list_task_groups`, `create_note`, `create_task`,
`create_subtask` and `link_entities`. Tool names may carry a prefix. If
there is no such connector, skip this section silently and work exactly as
the rest of this skill says.

**When:** once the update (or the corrected version, in a check job) has
been presented with the Assumptions and Check before you use it lists (step
13), and after the follow-up offer in step 14. Skip it for the Try it
example.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the quarterly people update and for a task
   about the same work. If either exists, show it and offer to update or
   reuse it.
2. **Ask once, for both, before the first write,** in two or three lines:
   that you can save the quarterly people update as a note and create one
   task with one subtask for each of the risk actions and decisions needed,
   linked to the note; the space and group (`list_spaces`,
   `list_task_groups`; suggest one, let the user pick); and who will be able
   to see the note. A new note is private to the user unless the tool is
   told otherwise: say so. The user may take one part and drop the other. If
   they already answered the AgentTask question for this job earlier in this
   session, use that answer and don't ask again. If they say no, go on
   without AgentTask and don't ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the quarterly people update as delivered, and the open
   questions or next steps; write "None" if there are none.
4. **Create the task** (`create_task`, then `create_subtask` for each of the
   risk actions and decisions needed, in the order and with the titles used
   in the quarterly people update), with one sentence on the goal in its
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

`examples/larkspur-q3-people-update-draft.md` is a draft Q3 2026 people update for the depot leadership team at Larkspur Freight, a fictional 600-person logistics firm, with problems planted in it. When the user says "try it", "show me" or "use the example", read that file, run the check job on it and list every problem you find before rewriting the update. The answers are in `sample-data/answer-key.md` in the pack's GitHub repo (github.com/JordzPope/claude-skills-hr-business-partners), outside this skill, so the user can check your work. Use the example's facts only for this; never carry them into a draft of the user's own case.

## Quality checks

- Every measure matches last quarter's name and definition, or the change is stated and last quarter restated.
- Every RAG status follows the stated rules when its figure is checked against its target.
- Every change and total is recalculated and correct, and each change is labelled as a percentage or in percentage points.
- Every Amber or Red measure has an action with an owner and a date.
- Casework appears only as counts by type, with no case detail, no interim step in a live case, and nothing that identifies a person or reveals a health detail or protected characteristic.
- Every decision needed has options, the cost or impact of each, and the date it's needed by.
- The summary is three lines or fewer and opens with the biggest risk.

## Guardrails

- The one rule for this pack: Claude drafts and checks the paperwork. A person hears the employee out and makes every decision about them. The update reports on groups and processes. Decisions in a case belong to the manager hearing it, so the update never reports an outcome before it's made or an action taken about an identifiable person.
- Personal data: use counts and grouped figures, follow your organisation's AI policy, and keep case files out of the chat. A leadership pack travels widely, so write it as if anyone in the business could read it.
- Fairness: measures and casework themes never mention protected characteristics. Where equality monitoring shows one group faring worse, report it in aggregate, above your small-group threshold, as something to investigate in the process.
- Law: casework is handled under the Acas Code of Practice on disciplinary and grievance procedures. Acas consulted on a revised Code from 30 July to 23 September 2026, so check which version is in force. Check the legal dates in step 10 on GOV.UK. This is a draft report, never legal advice.
- No invented facts: figures, targets, costs and dates come from the user or stay as [placeholders], and causes stay as questions until the evidence is in.
