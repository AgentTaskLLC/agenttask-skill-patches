---
name: performance-improvement-plan
description: Drafts or checks a performance improvement plan (PIP) for one employee under UK practice, with SMART objectives tied to the standard for the role, the support the manager will give, dated check-ins and a final review, and the possible outcomes, written for the line manager to own. Use when an HR business partner or manager asks for a PIP, a performance improvement plan, a performance action plan, an informal or formal capability plan, SMART targets for someone who is underperforming, or a check of a PIP before it goes to the employee.
---

> Modified by AgentTask on 2026-12-31: an optional AgentTask step was added. See AGENTTASK-CHANGES.md.

# Performance Improvement Plan

Produces a PIP the line manager can put their name to: the gap between the standard and current performance, SMART objectives, the support the manager commits to, dated check-ins and what can happen at the end. Or checks a PIP someone has already drafted. The manager gets a fair plan to run, ready for the meeting where they introduce it.

## When to use

- "One of my night-shift operatives is well under pick rate. Can you write a PIP?"
- "I need SMART objectives for a customer service adviser whose call quality has dropped."
- "We're moving to the formal stage of our capability policy. Draft the improvement plan."
- "Check this PIP the depot manager wrote before it goes to the employee."
- "What support should go into a performance plan for a newly promoted team leader?"

Wrong tool for conduct matters such as lateness or rudeness, which belong under the disciplinary policy, or for someone still in probation: use Probation Review. To plan the first conversation about the gap, use Difficult Conversation Prep.

## Inputs

Ask once for anything missing. Defaults in brackets.

1. **Essential:** the role, and the standard the employee isn't meeting, with where it's written down (job description, KPI, site target, procedure). [the standard in the job description]
2. **Essential:** the evidence of the gap: dated examples or figures for this employee, and what others in the same role achieve. [figures as pasted; no comparison available]
3. Is this informal, or a formal stage under your capability policy? [informal, before any formal stage]
4. How long the plan runs and how often you'll meet. [eight weeks, a check-in every two weeks]
5. Support already given or available: training, coaching, a buddy, equipment, changed duties. [none given yet]

Always ask one more question, and keep the answer to yes or no: "Do you know of anything, such as a health condition, a disability, caring responsibilities or a bereavement, that might be affecting performance?" Never ask for the details, for names or for protected characteristics. If the user includes them, work with roles and "a health matter has been raised", and say you've done so.

## Steps

1. Read what the user has given, including any attached job description, KPI report, capability policy or draft PIP. If they've given a draft PIP, this is a check job: run the Quality checks on it, list each problem with where it sits and why it matters, then write a corrected plan.
2. Ask for missing essentials in one message, five questions at most, showing the defaults, and always include the health question. If they say "just draft it", use the defaults, list them as assumptions, and put the health check at the top of **Check before you use it**.
3. Run the health and adjustments check before writing objectives. If the answer is yes, or the notes mention a health matter, an injury, a disability or pain at work, say the PIP should wait until the manager has talked it through with the employee, offered an occupational health referral, and considered reasonable adjustments under the Equality Act 2010. If the problem started after a change at work (a new area, kit or shift pattern), add that a risk assessment may be due too. Draft the plan with an "Adjustments agreed" field for the manager to complete, and keep the health details out of the document.
4. Define the gap for each standard: the standard as written, its source, the employee's current performance with dated evidence, and what others in the same role achieve where the user has it. The PIP target is the standard everyone in the role is held to. Flag any target set above it.
5. Write two to four SMART objectives, each one Specific (one task or behaviour), Measurable (a figure or an observable result), Achievable (within the standard others meet, with the support offered), Relevant (tied to the role's written standard) and Time-bound (a date). Rewrite anything about attitude, commitment or effort as what the manager would see or count. If that can't be done, drop it and tell the user why.
6. For each objective, write the support the manager will give, with an owner and a date: training, shadowing, a buddy, more frequent one-to-ones, changes to equipment or workload. Write it in the manager's voice ("I will book a refresher with the shift trainer by...") so the manager owns it.
7. Set the review schedule with real dates: a start meeting, check-ins at the agreed interval, and a final review. Each check-in records progress against every objective, the employee's comments and any change to the support. Check the dates against the employee's shift pattern and any booked leave.
8. Write the end-of-plan section without predicting the result. If the objectives are met, the plan closes and normal one-to-ones carry on. If there's progress short of the standard, the manager may extend the plan. If they aren't met, the next stage of [capability policy, section] may follow, decided at a meeting where the employee is heard. For a formal stage, name the capability policy, the statutory right to be accompanied by a colleague or trade union representative at a formal meeting that could lead to a warning, and the Acas Code of Practice on disciplinary and grievance procedures, which covers poor performance as well as misconduct.
9. Add space for the employee's comments and for both signatures, so the plan records that the employee was heard.
10. Run the Quality checks and fix what fails.
11. Present the plan, then **Assumptions** and **Check before you use it**: the health and adjustments check; that each target is the standard for everyone in the role; your capability policy's stages and timescales; which version of the Acas Code is in force; that the dates fit shifts and leave.
12. Offer a .docx, a one-page check-in record, or the Difficult Conversation Prep skill for the meeting where the manager introduces the plan.

## Output format

**Performance improvement plan: [role], [site]**

Owner: [line manager role]. Stage: [informal / formal stage [n] under [capability policy]]. Runs [start date] to [end date].

1. **Why this plan**: two or three factual sentences on the gap, with dates. No labels.
2. **Health and adjustments check**: asked on [date]. Anything affecting performance: [yes / no]. Occupational health referral: [offered on date / not needed]. Adjustments agreed: [list, or none].
3. **Objectives**

   | # | Standard and source | Current performance (evidence, dates) | Objective (SMART) | Measure | By when |
   | --- | --- | --- | --- | --- | --- |

4. **Support**

   | Objective | What I will do | Owner | By when |
   | --- | --- | --- | --- |

5. **Review schedule**

   | Date | Meeting | Who attends | Record kept by |
   | --- | --- | --- | --- |

6. **At the end of the plan**: the possible outcomes from step 8, the policy reference and, for a formal stage, the right to be accompanied.
7. **Employee's comments**: [space for the employee's own words]
8. **Signed**: [manager role, date]; employee [date]. The employee signs to confirm they've received the plan and can record any disagreement under their comments.

Two pages at most.

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `list_task_groups`, `create_note`, `create_task`,
`create_subtask` and `link_entities`. Tool names may carry a prefix. If
there is no such connector, skip this section silently and work exactly as
the rest of this skill says.

**When:** once the improvement plan (or the corrected version, in a check
job) has been presented with the Assumptions and Check before you use it
lists (step 11), and after the follow-up offer in step 12. If a health
matter means the plan should wait, offer only the note. Skip it for the Try
it example.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the performance improvement plan and for a task
   about the same work. If either exists, show it and offer to update or
   reuse it.
2. **Ask once, for both, before the first write,** in two or three lines:
   that you can save the performance improvement plan as a note and create
   one task with one subtask for each of the manager's support actions and
   review meetings, linked to the note; the space and group (`list_spaces`,
   `list_task_groups`; suggest one, let the user pick); and who will be able
   to see the note. A new note is private to the user unless the tool is
   told otherwise: say so. The user may take one part and drop the other. If
   they already answered the AgentTask question for this job earlier in this
   session, use that answer and don't ask again. If they say no, go on
   without AgentTask and don't ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the performance improvement plan as delivered, and the
   open questions or next steps; write "None" if there are none.
4. **Create the task** (`create_task`, then `create_subtask` for each of the
   manager's support actions and review meetings, in the order and with the
   titles used in the performance improvement plan), with one sentence on
   the goal in its description, and link the note to it (`link_entities`).
   When reusing a task, add only the subtasks it lacks. If the note is
   private and the task is not, say so: teammates who open the task cannot
   read the note.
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

`examples/larkspur-pip-draft.md` is a draft PIP for a night-shift warehouse operative at the Northampton depot of Larkspur Freight, a fictional 600-person logistics firm, with problems planted in it. When the user says "try it", "show me" or "use the example", read that file, run the check job on it and list every problem you find before writing a corrected plan. The answers are in `sample-data/answer-key.md` in the pack's GitHub repo (github.com/JordzPope/claude-skills-hr-business-partners), outside this skill, so the user can check your work. Use the example's facts only for this; never carry them into a draft of the user's own case.

## Quality checks

- Every objective has a measure, a target and a date, and ties to a standard written down for the role.
- No target is higher than the standard others in the same role are held to.
- No objective is about attitude, commitment or personality; each describes something the manager can see or count.
- The health and adjustments check is recorded before the start date, and any health factor raised pauses the plan for occupational health and reasonable adjustments, with no health detail in the document.
- Every objective has at least one support action the manager owns, with a date.
- The review schedule has real dates, with at least one check-in before the final review.
- The end-of-plan section lists the possible outcomes without announcing one, names the policy and, for a formal stage, the right to be accompanied.

## Guardrails

- The one rule for this pack: Claude drafts and checks the paperwork. A person hears the employee out and makes every decision about them. The manager owns this plan, runs every meeting and decides what happens at the end, after hearing the employee.
- Work with roles, never names. Follow your organisation's AI policy before adding case detail, and never paste in medical notes or fit notes.
- Hold the employee to the same written standard as everyone else in the role. Never infer or mention protected characteristics, and check the wording for loaded or biased language before the plan is shared.
- Law: your capability policy, the Acas Code of Practice on disciplinary and grievance procedures (it covers poor performance; Acas consulted on a revised Code in 2026, so check which version is in force), Acas guidance on managing performance (acas.org.uk), and the Equality Act 2010, including the duty to make reasonable adjustments. From 1 January 2027 the unfair dismissal qualifying period is due to fall to six months (check GOV.UK), so more employees on a PIP will have that protection. This is a draft to check against your policy, and it is not legal advice; take advice on anything contentious.
- Standards, figures, dates and policy references come from the user or stay as placeholders.
