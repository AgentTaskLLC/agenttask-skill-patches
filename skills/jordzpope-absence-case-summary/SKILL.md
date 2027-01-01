---
name: absence-case-summary
description: Drafts or checks a factual absence case summary for an occupational health referral or a sickness absence review meeting under UK practice, with the absence record, the job's demands, support and reasonable adjustments tried, the sick pay position and the questions for OH, keeping health detail to the minimum the document needs. Use when an HR business partner, HR adviser or manager asks for an OH referral, an occupational health referral letter, a sickness absence case summary, a summary for a stage 1 or stage 2 absence review, a long-term sickness case note, or a check of a referral or absence summary before it is sent.
---

> Modified by AgentTask on 2026-12-31: an optional AgentTask step was added. See AGENTTASK-CHANGES.md.

# Absence Case Summary

Produces the factual summary that goes to occupational health with a referral, or to the manager before an absence review meeting: the absence record, what the job involves, what support and adjustments have been tried, and either the questions for OH or the policy and pay position. Or checks one someone has drafted. Health data is special category data, so this skill keeps less than people usually write down.

## When to use

- "Write an OH referral for a night-shift operative with six spells of absence this year."
- "Summarise this absence record for a stage 1 review meeting next week."
- "What questions should I ask occupational health about a driver's back problem?"
- "Check this referral before it goes to OH."
- "Pull together the case summary for a long-term sickness review."

Wrong tool for deciding whether someone is fit to work, whether they're disabled, or what happens at the review. OH advises, and the manager decides after meeting the employee.

## Inputs

Ask once for anything missing. Defaults in brackets.

1. **Essential:** the purpose: an OH referral or an absence review meeting. [OH referral]
2. **Essential:** the absence record: each spell's first and last day, shifts or working days lost, and the reason exactly as recorded on the self-certificate or fit note, plus any fit note advice.
3. The job: role, hours or shift pattern, physical demands and safety-critical duties such as driving or forklift work. [from an attached job description, otherwise placeholders]
4. Support and adjustments so far: return-to-work meetings, adjustments tried or requested, dates and results. [none recorded]
5. For an OH referral: whether the employee has been told about it, seen it and agreed. [not yet, so the summary is marked not ready to send]
6. For a review meeting: the policy trigger and stage, and the sick pay position from payroll. [placeholders]

Never ask for a diagnosis, medical history, medication, anything about family members' health, protected characteristics, or the employee's name or contact details. If the user gives any of these, leave them out and say what kind of detail you removed, without repeating it.

## Steps

1. Read what the user has given, including any attached absence report, fit notes or policy. If they've given an existing summary or referral, this is a check job: run the Quality checks on it, list each problem with where it sits and why it matters, then write a corrected version.
2. Ask for missing essentials in one message, five questions at most, showing the defaults. If they say "just draft it", use the defaults, leave placeholders and list the assumptions.
3. Minimise the health detail before anything else. Keep only what this document needs: dates, shifts lost, the reason at the level it appears on the self-certificate or fit note, and what a fit note says the person may be fit for. Remove diagnoses beyond that, past medical history, medication, health information passed on by colleagues or managers, anything about family members, and any guess about causes or whether the absence is genuine. Tell the user, in one line, what kinds of detail you removed so they can tidy their own records too.
4. Build the absence record table: spell, first day, last day, shifts or days lost, reason as recorded, how it was certified. Count against the employee's own working pattern, add the totals up yourself and flag any total the user gave that doesn't match. If the policy uses the Bradford Factor (spells squared, multiplied by total days lost, usually over 52 weeks), recalculate it. If the records mark a spell as pregnancy-related, leave it out of any trigger count and say so. If they mark a spell as disability-related, flag it for the manager to consider whether discounting it is a reasonable adjustment. Record the label only, never the detail behind it.
5. Describe the job in terms OH can use: tasks, physical demands, hours and shifts, safety-critical duties, and which parts of the role the recorded reason may affect. Facts only.
6. Record support and adjustments with dates: return-to-work meetings, adjustments tried and how they went, requests made and the answer given. Under the Equality Act 2010, employers must make reasonable adjustments where a disabled employee is put at a substantial disadvantage. Whether someone meets the disability definition is a legal question, so leave it open and ask OH for its view. Never write that no adjustment is possible; record what was considered and the reason given.
7. For an OH referral, write questions about function and fitness for the role. The standard set: Is the employee fit for their role now? If not, when is a return likely, and would a phased return help? What adjustments to duties, hours or equipment might help them return or stay at work? Is anything likely to affect future attendance, in general terms? In OH's view, is the disability definition in the Equality Act 2010 likely to apply? For a safety-critical role, is anything affecting fitness for those duties? (A driver is responsible for telling the DVLA about a notifiable condition.) Never ask OH for a diagnosis or medical records.
8. For an OH referral, add the consent section. The employee should know why they're being referred and what will be shared, should see the referral before it goes, and will be asked by OH before its report is released. If the referral asks OH to contact the employee's GP or specialist, the Access to Medical Reports Act 1988 applies: written consent first, and the employee can see the report before it's supplied. If any of this hasn't happened, put **Not ready to send** at the top.
9. For a review meeting, add the policy position and the pay position. Give the trigger and stage as the policy words them, with the numbers. For sick pay: since April 2026 there are no Statutory Sick Pay waiting days and no lower earnings limit, so SSP is paid from day one of an absence that qualifies (check the current qualifying rules and rate on GOV.UK). Flag any SSP figure that applies waiting days to absence from April 2026. Add company sick pay used and remaining from payroll. List the options the policy allows at this stage without recommending one. Pay and policy detail stays out of an OH referral.
10. Keep the language neutral and factual. Use labels such as "persistent" or "pattern" only where the policy defines them and the dates show it, and never comment on character or social media.
11. Run the Quality checks and fix what fails.
12. Present the summary, then **Assumptions** and **Check before you use it**: dates and counts against the HR system, that the employee has seen and agreed to the referral, the policy trigger, sick pay figures from payroll, and the current SSP rules on GOV.UK.
13. Offer a .docx, or a short plain-English note for the employee explaining what the referral says and why.

## Output format

**Absence case summary: [case reference]** · Purpose: [OH referral / absence review meeting] · Prepared by [role], [date]
[If not ready: **Not ready to send:** [what's outstanding, e.g. the employee hasn't seen the referral]]

1. **Role and work pattern:** [role, site, shift pattern, hours]. Demands: [physical, safety-critical]. Length of service: [years and months].
2. **Absence record** ([period, e.g. rolling 12 months to date])
   | Spell | First day | Last day | Shifts lost | Reason as recorded | Certified by |
   Totals: [n] spells, [n] shifts lost. [Bradford Factor: [n], if the policy uses it.]
3. **Fit note advice:** [what the latest fit note says the employee may be fit for, or "none"]
4. **Support and adjustments**
   | Date | Support or adjustment | Asked for by | Result or status |
For an OH referral, finish with:

5. **Questions for occupational health:** [numbered, from step 7, plus the manager's own]
6. **Consent:** told on [date] by [role]; saw this referral on [date]; agreed [yes/no]. GP or specialist report requested: [yes/no; if yes, written consent on [date]].

For a review meeting, finish with:

5. **Policy position:** trigger [as worded], reached on [date]; current stage [n].
6. **Sick pay:** SSP [status]; company sick pay [used] of [entitlement], ends [date].
7. **Options the policy allows at this stage:** [list, no recommendation]. The manager decides after the meeting.

One page, two at most with the table.

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `create_note` and `update_note`. Tool names may carry a
prefix. If there is no such connector, skip this section silently and work
exactly as the rest of this skill says.

**When:** after step 12, once the user has checked the summary, and only if
their organisation's policy allows absence data in AgentTask; ask that in
the same question. Use the case reference, never the employee's name, keep
any "Not ready to send" mark, and add no health detail. Not for the built-in
example.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the absence case summary. If there is one,
   offer to update it (`update_note`) instead of making a second one.
2. **Ask once, before the first write,** in two or three lines: that you can
   save the absence case summary as a note, its title, the space
   (`list_spaces`; suggest one, let the user pick), and who will be able to
   see it. A new note is private to the user unless the tool is told
   otherwise: say so. If the user already answered the AgentTask question
   for this job earlier in this session, use that answer and don't ask
   again. If they say no, go on without AgentTask and don't ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the absence case summary as delivered, and the open
   questions or next steps; write "None" if there are none.
4. **Say what was saved,** with its link.

Never put secrets, keys or private customer data in a note, task or comment.
This skill's results can hold personal, legal or financial details. Keep the
note private, and say so in your question. This step changes nothing else in
this skill: it comes after the skill's own result and does not replace any
file or message the skill asks for. If a call to AgentTask fails, say so in
one line and carry on.

## Try it

`examples/larkspur-absence-summary-draft.md` is a draft absence case summary for a review meeting, from the Northampton night shift at Larkspur Freight, a fictional 600-person logistics firm, with problems planted in it. When the user says "try it", "show me" or "use the example", read that file, run the check job on it and list every problem you find before rewriting it. The answers are in `sample-data/answer-key.md` in the pack's GitHub repo (github.com/JordzPope/claude-skills-hr-business-partners), outside this skill, so the user can check your work. Use the example's facts only for this; never carry them into a draft of the user's own case.

## Quality checks

- Every health detail is a dated absence reason as recorded or fit note advice: no diagnosis beyond it, history, medication, hearsay, family health or guesswork.
- The shifts or days in the table add up to the stated totals, and any trigger score recalculates to the same number.
- Any OH referral, made or planned, records that the employee was told, saw it and agreed; otherwise the summary is marked not ready to send.
- Adjustments tried or requested appear with dates and results, and an OH referral asks OH about adjustments.
- Any sick pay statement applies no waiting days to absence from April 2026, and an OH referral contains no pay or policy-stage detail.
- The questions to OH ask about function and fitness for the role, never a diagnosis or medical records.
- People are named by role, no protected characteristics appear, and nothing comments on whether the absence is genuine.

## Guardrails

- The one rule for this pack: Claude drafts and checks the paperwork. A person hears the employee out and makes every decision about them. This summary informs OH and the manager; it never judges fitness or disability or recommends what happens next.
- Health data is special category data under UK GDPR and the Data Protection Act 2018. Many organisations' AI policies bar it from AI tools altogether, so check yours first; if in doubt, paste dates and recorded reasons only, with no name and a case reference. Never ask for more health detail than the document needs.
- Apply the policy trigger the same way to everyone, leave pregnancy-related absence out of trigger counts, and flag disability-related absence for the manager to consider. Never infer a health condition, disability or other protected characteristic from the record.
- This draws on the Equality Act 2010, the Access to Medical Reports Act 1988, the ICO's guidance on handling information about workers' health, Acas guidance on managing sickness absence and the SSP rules on GOV.UK, which changed in April 2026 under the Employment Rights Act 2025. Check the current versions. This is a draft summary, never legal or medical advice.
- Dates, counts, reasons and pay figures come from the user's records or stay as placeholders.
