---
name: probation-review
description: Drafts or checks an end-of-probation review for one employee under UK practice, with the evidence against each probation objective, the support given, the key dates including the six-month service point, and the options for the manager (confirm, extend where the contract allows, or move to a formal process). Use when an HR business partner or manager asks for a probation review, an end of probation report, a probation assessment, notes for a probation meeting, help preparing to pass, extend or fail a probation, or a check of a probation review before the meeting.
---

> Modified by AgentTask on 2026-12-31: an optional AgentTask step was added. See AGENTTASK-CHANGES.md.

# Probation Review

Produces the review a manager takes into an end-of-probation meeting: the dates that matter, the evidence against each objective, the support given and the options open to the manager. Or checks a review someone has already drafted. The manager walks in with the evidence in one place and makes the call after hearing the employee.

## When to use

- "My new transport planner's probation ends next month and I'm not sure they've made it. Help me write the review."
- "Can we extend probation, and what would we need to put in writing?"
- "Pull these one-to-one notes and KPIs into a probation report against the objectives we set."
- "Check this probation review before the manager meets the employee on Wednesday."
- "With the six-month rule coming in, what does an extension into 2027 mean for us?"

Wrong tool for the letter confirming the outcome, which follows the manager's decision, or for a performance gap after someone has passed probation: use Performance Improvement Plan for that.

## Inputs

Ask once for anything missing. Defaults in brackets.

1. **Essential:** the role, the start date and the probation end date. [six-month probation from the start date]
2. **Essential:** the objectives or standards set at the start, and the evidence for each: review notes, KPI reports, training records, dated examples. [objectives as written in the probation plan; evidence as pasted]
3. What the contract or probation policy says: length, whether it can be extended, by how much and how many times, and notice during probation. [no extension clause seen: treat extension as unavailable until confirmed; notice during probation: the statutory minimum of one week]
4. The reviews held so far, and the dates any concerns were raised with the employee. [not given: leave review dates as placeholders and flag them]
5. The date of the review meeting. [within the last two weeks of probation]

If absence or a personal matter might be part of the picture, ask only: "Is there anything, such as a health condition, a disability or caring responsibilities, that may be affecting performance? Yes or no is enough." Never ask for names, health details or protected characteristics. If the user includes them, work with roles and "a health matter has been raised", and say you've done so. If the user says "just draft it", leave the health field as [yes / no] and flag it under Check before you use it.

## Steps

1. Read what the user has given, including any attached contract, probation plan, one-to-one notes or draft review. If they've given a draft review, this is a check job: run the Quality checks on it, list each problem with where it sits and why it matters, then write a corrected review.
2. Ask for missing essentials in one message, five questions at most, showing the defaults. If they say "just draft it", use the defaults and list them as assumptions.
3. Set out the dates first, because the options depend on them: start date, probation end date, review meeting date, the date the employee reaches six months' service (complete at the end of the day before the six-month anniversary of the start date, so a 4 May start completes six months at the end of 3 November), and the date employment would end under each option. Count service to the end of notice. Statutory minimum notice (one week once someone has a month's service) counts towards service even when it's paid in lieu, so a decision made shortly before the six-month point can land after it.
4. Apply the qualifying-period change. Under the Employment Rights Act 2025, from 1 January 2027 the qualifying period for ordinary unfair dismissal falls from two years to six months (check the commencement date and any transitional rules on GOV.UK). For each option, say whether employment could end on or after 1 January 2027 with six months' service or more. Where it could, the employee is likely to have unfair dismissal protection by then, so any dismissal needs a fair reason and a fair process. Add that discrimination, whistleblowing and other automatically unfair reasons need no qualifying service, so the evidence has to stand up at any length of service.
5. Build the evidence table, one row per objective as it was set and shared with the employee. For each: evidence that it's met, evidence that it isn't, the source and date of each item, and a status of met, partly met, not met or not enough evidence. Mark any objective added or changed after the start, with the date it changed.
6. Turn opinion into evidence. Phrases such as "attitude isn't right", "not a good fit", "doesn't seem keen" or "not one of us" either become a dated, observable example or move to a list of points the manager must evidence or drop. "Fit" language is where bias hides, so flag every instance.
7. Check the process was fair. Was each concern raised with the employee before this review, and when? Was support given: induction, training, a buddy, extra one-to-ones? Flag any concern the employee will hear for the first time at this meeting, and note that the manager may want to give them a chance to respond and improve on it before deciding.
8. Check for health or absence factors. If the answer to the health question is yes, or the evidence shows absence affecting an objective, flag that the Equality Act 2010 duty to make reasonable adjustments may apply, that disability-related absence should not simply count against an objective, and that an occupational health referral may be needed before any decision. Keep the details out of the review.
9. Set out the options without choosing between them:
   - **Confirm:** what the evidence shows, and any development points for the months ahead.
   - **Extend:** only where the contract or policy allows it. Quote the clause and stay within its length and number of extensions. Give the new end date, the objectives still open with measures and dates, the support, a mid-extension review date, and whether the new end date crosses six months' service on or after 1 January 2027 (step 4). Confirm an extension in writing before the original end date, and check what the contract says happens if that date passes.
   - **Formal process:** which procedure applies (probation, capability or disciplinary), the invitation, the right to be accompanied at a formal hearing, and that the outcome is decided only after the employee has been heard. Where the employee would have unfair dismissal protection, follow a fair capability or disciplinary process in line with the Acas Code of Practice on disciplinary and grievance procedures.
10. Draft the meeting plan: what the manager will share, open questions for the employee ("How do you think the first months have gone?", "What's got in the way?", "What would help?") and space to record their answers. The decision comes after the employee has been heard.
11. Run the Quality checks and fix what fails.
12. Present the review, then **Assumptions** and **Check before you use it**: the commencement date and transitional rules on GOV.UK; your contract's probation and extension terms; your probation policy's notice and appeal terms; that every concern was raised before the review; whether occupational health input is needed.
13. Offer a .docx, an invitation to the review meeting, or the Performance Improvement Plan skill to turn open objectives into a SMART plan if the manager chooses to extend.

## Output format

**Probation review: [role], [site]**

Prepared by [role] for [manager role]. Draft for the review meeting on [date].

1. **Key dates**

   | Date | What |
   | --- | --- |
   | [date] | Start date |
   | [date] | Probation end date (contract clause [ref]) |
   | [date] | Six months' service |
   | [date] | Review meeting |
   | [date] | Latest date to confirm an extension in writing |

2. **Evidence by objective**

   | # | Objective as set (date set) | Evidence it is met | Evidence it is not | Sources and dates | Status |
   | --- | --- | --- | --- | --- | --- |

3. **Support given**: induction, training, reviews and one-to-ones, with dates.
4. **Concerns raised before this review**

   | Concern | Date first raised | How (meeting, email) | Employee's response |
   | --- | --- | --- | --- |

5. **Points to evidence or drop**: opinion statements that still lack a dated example.
6. **Factors to check before a decision**: health, adjustments or absence [yes / no only], occupational health [needed / not needed].
7. **Options for the manager**

   | Option | What it needs | Dates | Service when employment could end, and on or after 1 Jan 2027? | What follows |
   | --- | --- | --- | --- | --- |
   | Confirm | | | | |
   | Extend | | | | |
   | Formal process | | | | |

8. **Meeting plan**: what to share, questions to ask, space for the employee's answers.

Two pages at most. The manager records the decision and reasons after the meeting, in their own words.

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `create_note` and `update_note`. Tool names may carry a
prefix. If there is no such connector, skip this section silently and work
exactly as the rest of this skill says.

**When:** once the review (or the corrected version, in a check job) has
been presented with the Assumptions and Check before you use it lists (step
12), and after the follow-up offer in step 13. The manager's decision comes
later and is not part of this note. Skip it for the Try it example.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the probation review. If there is one, offer to
   update it (`update_note`) instead of making a second one.
2. **Ask once, before the first write,** in two or three lines: that you can
   save the probation review as a note, its title, the space (`list_spaces`;
   suggest one, let the user pick), and who will be able to see it. A new
   note is private to the user unless the tool is told otherwise: say so. If
   the user already answered the AgentTask question for this job earlier in
   this session, use that answer and don't ask again. If they say no, go on
   without AgentTask and don't ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the probation review as delivered, and the open
   questions or next steps; write "None" if there are none.
4. **Say what was saved,** with its link.

Never put secrets, keys or private customer data in a note, task or comment.
This skill's results can hold personal, legal or financial details. Keep the
note private, and say so in your question. This step changes nothing else in
this skill: it comes after the skill's own result and does not replace any
file or message the skill asks for. If a call to AgentTask fails, say so in
one line and carry on.

## Try it

`examples/larkspur-probation-review-draft.md` is a draft probation review for a transport planner at Larkspur Freight, a fictional 600-person logistics firm, with problems planted in it. When the user says "try it", "show me" or "use the example", read that file, run the check job on it and list every problem you find before writing a corrected review. The answers are in `sample-data/answer-key.md` in the pack's GitHub repo (github.com/JordzPope/claude-skills-hr-business-partners), outside this skill, so the user can check your work. Use the example's facts only for this; never carry them into a draft of the user's own case.

## Quality checks

- Every objective has at least one dated piece of evidence with its source, or is marked "not enough evidence".
- No opinion or "fit" statement stands without a dated, observable example; any that does sits under points to evidence or drop.
- Every concern shows the date it was first raised with the employee, and any raised for the first time at this review is flagged.
- An extension appears as an option only where the contract or policy allows one, and its length and number stay within the clause, quoted or left as a placeholder.
- The key dates include the six-month service date, and each option states whether employment could end on or after 1 January 2027 with six months' service or more.
- Any health, disability or absence factor is flagged for adjustments and occupational health before a decision, with no health detail in the review.
- The review sets out every option and chooses none.

## Guardrails

- The one rule for this pack: Claude drafts and checks the paperwork. A person hears the employee out and makes every decision about them. This review lays out the evidence and the options; the manager decides, after hearing the employee in the review meeting.
- Work with roles, never names. Follow your organisation's AI policy before adding case detail, and never paste in medical notes or fit notes.
- Measure the employee against the objectives set for the role at the start, the same ones anyone else in the role would face. Never infer or mention protected characteristics, and check the wording for "fit", age-coded or other loaded language.
- Law: the Employment Rights Act 2025 change to the unfair dismissal qualifying period (check the commencement date and transitional rules on GOV.UK), the Equality Act 2010, Acas guidance on probation and on managing performance (acas.org.uk), and the Acas Code of Practice on disciplinary and grievance procedures if a formal process follows. Acas consulted on a revised Code in 2026, so check which version is in force. This is a draft to check against your contract and policy, and it is not legal advice; take advice on anything contentious.
- Dates, objectives, evidence and contract terms come from the user or stay as placeholders.
