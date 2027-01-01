---
name: workforce-data-readout
description: Drafts or checks a workforce data readout for a UK HR business partner, turning a headcount, starters, leavers and absence export into three to five points that need action, with every rate recalculated from the counts, like-for-like comparisons, small groups protected and a watch list for moves too small or too recent to act on. Use when an HRBP asks to analyse a workforce export, make sense of HR data, work out turnover or absence rates, write up people metrics for a leadership meeting, find what the numbers are saying before a quarterly review, or check a colleague's HR data commentary or dashboard notes before they go out.
---

> Modified by AgentTask on 2026-12-31: an optional AgentTask step was added. See AGENTTASK-CHANGES.md.

# Workforce Data Readout

Turns a raw HR export into the few points a leadership team should act on, with the working shown so the numbers survive questions. Or checks a readout someone else wrote, recalculating every figure from the export. It saves the evening spent in a spreadsheet before a leadership meeting.

## When to use

- "Here's our HR system export for Q3. What do the numbers say?"
- "Turn this headcount, absence and turnover data into talking points for the ops leadership meeting."
- "Is night-shift turnover actually a problem or am I imagining it?"
- "Check my colleague's readout before it goes to the directors."
- "Work out our turnover rate properly from this spreadsheet."

Wrong tool for the finished quarterly report to the leadership team (use Quarterly People Update, which takes these points as its input) or for any decision about one person's absence or performance.

## Inputs

Ask once for anything missing. Defaults in brackets.

1. **Essential:** the export, attached or pasted: headcount at the start and end of the period, starters, leavers (voluntary and other), and absence days or rates, by team, site or shift. Grouped figures only, with no names or employee numbers.
2. **Essential:** the period and the readers. [the last full quarter, for the area's leadership team]
3. The definitions your organisation uses. [turnover = leavers ÷ average headcount of the same group over the same period × 100; absence rate = working days lost to sickness ÷ working days available × 100]
4. Targets and comparisons. [your own targets and the same period last year; external benchmarks only if you give the source and its definition]
5. The smallest group to show as a rate. [10 people; smaller groups show as counts only]

Never ask for absence reasons by person, fit notes, names or protected characteristics. If the export holds them, work from the totals, say you've set the rest aside, and suggest the user removes them from the file.

## Steps

1. Read what the user has given, including attachments. If they've given a readout, dashboard commentary or slide notes alongside the data, this is a check job: recalculate every figure from the export, run the Quality checks, list each problem with where it sits and why it matters, then write a corrected readout.
2. Ask for missing essentials in one message, five questions at most, with the defaults shown. If the user says "just draft it", use the defaults and list them as assumptions.
3. Check the data before reading anything into it. For every group, start headcount plus starters minus leavers should equal end headcount, and the groups should add up to the total. Note gaps, whether agency workers are in or out, and any mix of headcount and FTE. List what fails, then carry on with the figures that hold.
4. Recalculate every rate from the counts:
   - **Turnover (crude turnover rate):** leavers ÷ average headcount × 100, where the leavers and the headcount belong to the same group over the same period. Average headcount is (start + end) ÷ 2, or the mean of the monthly figures if the export has them. Show total and voluntary turnover separately.
   - **Period:** label every rate with its period. Annualise a quarter only by saying so (quarterly rate × 4, marked "annualised"), and ask for a rolling 12-month figure when the system can produce one.
   - **Absence (lost-time rate):** days or hours lost ÷ days or hours available × 100, keeping headcount and FTE apart. Average monthly rates across a quarter only within the same group.
   - **Stability index**, if service data is given: people with a year's service or more today ÷ headcount a year ago × 100.
5. Compare like with like: the same group, period and definition. Set a quarterly rate against a quarterly figure and an annualised rate against an annual target. For seasonal work (peak season, summer holidays), compare with the same months last year.
6. Decide what counts as a signal:
   - One month's change, or a run of fewer than six months, goes on the watch list. Call something a trend only with six or more monthly points, or the same period last year, behind it.
   - Groups under the threshold in Input 5 show as counts with a small-base note and never top a ranking. Two leavers in a team of six reads as 33% and still means two people, whom their colleagues can name.
   - Rank the rest by how many people are involved, the likely cost and the link to the area's targets.
7. Write three to five action points. Each gives the figure with its period and comparison, what it might mean (written as a question to test), what would confirm it (exit interview themes, rota and overtime data, return-to-work notes in aggregate), a suggested next step with an owner by role, and a date to look again.
8. Add the watch list and the data notes: what didn't reconcile, which groups show as counts, the definitions used and what the data can't tell you.
9. Run the Quality checks below and fix what fails before showing anything.
10. Present the readout, then a short **Assumptions** list and a **Check before you use it** list: that the export is complete, how agency workers are counted, your organisation's definitions and the target figures.
11. Offer a .docx, a three-bullet version for the meeting, or the Quarterly People Update skill to take the points to the leadership team.

## Output format

**Workforce data readout: [area], [period]**
Source: [export name, date run]. Definitions: [turnover], [absence]. Groups under [10] shown as counts.

**Headline figures**

| Measure | This period | Comparison ([period]) | Target | Note |
| --- | --- | --- | --- | --- |
| Headcount at [date] | | | | |
| Turnover, total ([period], and annualised) | | | | |
| Turnover, voluntary | | | | |
| Absence rate | | | | |
| Starters | | | | |

**Points that need action** (three to five, largest first)

### 1. [One sentence with the number in it]
- **What the data shows:** [figure, period, comparison]
- **What it might mean:** [a question to test]
- **What would confirm it:** [data or conversations]
- **Next step:** [action], owner [role], look again on [date]

**Watch list**: [moves too small or too recent to act on, each with a date to recheck]

**Data notes**: [reconciliation results, groups shown as counts, gaps, definitions used]

One page, plus the data notes.

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `list_task_groups`, `create_note`, `create_task`,
`create_subtask` and `link_entities`. Tool names may carry a prefix. If
there is no such connector, skip this section silently and work exactly as
the rest of this skill says.

**When:** once the readout (or the corrected version, in a check job) has
been presented with the Assumptions and Check before you use it lists (step
10), and after the follow-up offer in step 11. Skip it for the Try it
example.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the workforce data readout and for a task about
   the same work. If either exists, show it and offer to update or reuse it.
2. **Ask once, for both, before the first write,** in two or three lines:
   that you can save the workforce data readout as a note and create one
   task with one subtask for each of the points that need action, linked to
   the note; the space and group (`list_spaces`, `list_task_groups`; suggest
   one, let the user pick); and who will be able to see the note. A new note
   is private to the user unless the tool is told otherwise: say so. The
   user may take one part and drop the other. If they already answered the
   AgentTask question for this job earlier in this session, use that answer
   and don't ask again. If they say no, go on without AgentTask and don't
   ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the workforce data readout as delivered, and the open
   questions or next steps; write "None" if there are none.
4. **Create the task** (`create_task`, then `create_subtask` for each of the
   points that need action, in the order and with the titles used in the
   workforce data readout), with one sentence on the goal in its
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

`examples/larkspur-q3-workforce-readout.md` holds a Q3 2026 HR system export and a colleague's draft readout from Larkspur Freight, a fictional 600-person logistics firm, with problems planted in the readout. When the user says "try it", "show me" or "use the example", read that file, recalculate the figures from the export, run the check job on the readout and list every problem you find before rewriting it. The answers are in `sample-data/answer-key.md` in the pack's GitHub repo (github.com/JordzPope/claude-skills-hr-business-partners), outside this skill, so the user can check your work. Use the example's facts only for this; never carry them into a draft of the user's own case.

## Quality checks

- Every rate in the readout matches a recalculation from the export's counts, to one decimal place.
- Every turnover rate divides a group's leavers by the average headcount of that same group over the same period.
- Every rate names its period, and every comparison sets like against like: quarterly against quarterly, annualised against an annual target.
- No trend is claimed from fewer than six monthly points unless it's compared with the same period last year; shorter moves sit on the watch list.
- No group under the threshold appears as a rate or in a ranking, and no figure or comment lets a reader work out who an individual is.
- For every group, start headcount plus starters minus leavers equals end headcount, and the groups sum to the total.
- Every action point has a figure, an owner by role and a date to look again.

## Guardrails

- The one rule for this pack: Claude drafts and checks the paperwork. A person hears the employee out and makes every decision about them. This readout describes groups. It never picks out a person for an absence trigger, a capability process or a retention conversation; each of those starts with a manager talking to the employee.
- Personal data: use grouped or anonymised exports, and follow your organisation's AI policy before uploading anything. Sickness data is health data, special category data under UK GDPR, so keep it at group level and check the ICO's employment practices guidance on how your organisation may use it. Never produce individual absence lists or Bradford Factor scores in a readout.
- Fairness: equality monitoring figures, if the export has them, appear only in aggregate and above the threshold. Never infer a characteristic from the data. Wherever absence triggers come up, note that disability-related absence may call for reasonable adjustments under the Equality Act 2010; Acas guidance on managing absence covers this.
- Law: statutory sick pay has been payable from the first day of absence since April 2026, which raises the cost of short absences. Check the current position on GOV.UK. This is a draft analysis, never legal advice.
- No invented facts: every figure comes from the export or the user. Benchmarks appear only with the user's source and definition, and causes stay as questions until someone confirms them.
