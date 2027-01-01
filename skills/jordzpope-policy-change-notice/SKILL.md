---
name: policy-change-notice
description: Drafts or checks the notice that tells staff about a change to an HR policy or a term of employment in the UK or the US, saying what is changing, why, from when, what staff need to do, where the full policy is and how they confirm they've read it, in plain words, with a briefing line for managers and the steps to take first when a contractual term changes. Use when an HR manager, HR adviser or people operations lead asks for a policy change notice, a policy update email, a staff announcement about a new or updated policy, a letter about a change to terms and conditions, a handbook update notice, a policy acknowledgement form, or a check of a change notice before it goes out.
---

> Modified by AgentTask on 2026-12-31: an optional AgentTask step was added. See AGENTTASK-CHANGES.md.

# Policy Change Notice

Produces the notice staff read when a policy or a term of their employment changes: what's changing, why, from when, what they need to do, where to read the full policy and how to confirm they've read it, plus a line for managers to brief their teams. Or checks a notice someone has drafted. When a contractual term changes, it also lists the steps the law needs before the notice goes out.

**Data rule, before anything else:** never put real employees' names or identifying data into the chat: no names, employee or payroll numbers, National Insurance or Social Security numbers, passport, visa or share code details, tax references, dates of birth, home addresses, contact or bank details, and no health information. Replace people with made-up labels (A, B, C) and work from roles, counts, dates and document titles. If any of this appears in what the user shares, don't repeat it or work from it: say so plainly, ask them to remove it (start a new chat if their tool can't delete it), and carry on with labels.

## When to use

- "We've updated the sickness absence procedure. Write the email to staff."
- "Draft a notice about the new harassment policy for the factory noticeboards."
- "We're moving to a PTO bank in January. How do we tell US employees?"
- "Can we change the night shift premium with a month's notice?"
- "Check this policy update before it goes to everyone."

Wrong tool for deciding whether a policy is lawful in the first place (use Handbook Policy Review) or for briefing leaders on what a new law means (use Law Change Briefing).

## Inputs

Ask once for anything missing. Defaults in brackets.

1. **Essential: where your staff work:** UK (England, Scotland and Wales; say if Northern Ireland), US (federal plus the states where you have employees), or both. [no default; ask]
2. **Essential:** what's changing: the policy or term, the old position and the new one, or attach both versions. [no default; ask]
3. Why it's changing: a new law, an audit finding or a business reason. [one line from you; a law change is named in plain words]
4. Who it applies to (sites, roles, states) and the date it takes effect. [everyone in the countries above; the date stays a placeholder until you confirm it]
5. Whether it touches anything in contracts (pay, hours, holiday, sick pay, place of work, notice, benefits), and any recognised union, staff forum or collective agreement. [non-contractual; no union]
6. How staff will read the full policy and confirm they've read it. [an electronic confirmation in your HR system, with a printed copy and a sign-off sheet on site for staff without a work computer]

Never ask for names or anyone's individual circumstances. The notice goes to groups. Where someone's situation needs handling differently (they're on leave, or they object), say a manager or HR will speak to them and leave the detail out.

## Steps

Numbers in square brackets in these steps and the Quality checks are defaults. Use the user's own figure if they give one; otherwise use the default without asking.

1. Read what the user has given, including any attached policy or draft. If they've given an existing notice, this is a check job: run the Quality checks on it, list every problem with where it sits and why it matters, then write the corrected notice.
2. Ask for missing essentials in one message, five questions at most, showing the defaults. If they say "just draft it", use the defaults and list the assumptions, but still ask where staff work, because it has no default.
3. Read `rules/uk.md` for UK staff, `rules/us.md` for US staff, or both if staff work in both countries, and then produce separate UK and US notices. Write each in that country's spelling and terms (UK: organisation, holiday, National Insurance number; US: organization, PTO or vacation, Social Security number). For US staff, check federal rules and then each state where staff work.
4. Sort the change into one of three kinds, because the kind sets what has to happen before the notice goes:
   - **A change the law makes**, such as a new statutory right. No agreement is needed. Say what the law now requires and from when, and update contracts and the handbook to match.
   - **A non-contractual policy or procedure.** The organisation can change it after telling staff. Give at least [two] weeks' notice before it takes effect, and consult the staff forum or union if you have one.
   - **A contractual term.** Follow the steps in the rules file before sending. UK: agreement from each person, or through a collective agreement with a recognised union, after consultation; a written statement of the change at the earliest opportunity and within one month of it (before it takes effect is good practice); and, if dismissal and re-engagement is being considered, the statutory Code of Practice, the collective consultation thresholds and the new restrictions expected in 2027 (check the start date on GOV.UK). US: changes apply going forward only; pay and vacation already earned stay; check each state's rules on notice of pay changes; and bargain first if a union represents the staff. If these steps haven't been taken, mark the notice "Draft: do not send", list the steps under Before you send, and recommend employment counsel.
5. Write the notice in plain words, under [300] words. Open with what's changing and the date. Then the before and after, why in one or two sentences, who it applies to, what staff need to do and by when, where to read the full policy (a link and where to find a printed copy), who to ask and how to confirm. Use "you" and "we" and short sentences. Leave out legal citations; if a new law is the reason, name it in plain words ("a new law, the Employment Rights Act 2025").
6. Keep reading and agreeing apart. A read confirmation shows the person saw the notice. For a contractual change, add a separate agreement line the person signs or confirms, and say what happens if they don't agree (a conversation with a named role before the date). Silence or carrying on working never counts as agreement.
7. Set a confirmation route for every group: an electronic confirmation for staff with a work device; a sign-off sheet or kiosk at each site for shift staff; a deadline of [10] working days; who chases; where the record is kept. Where a law requires a signed or electronic acknowledgement (for example New York's electronic monitoring notice), make it required and keep it on file.
8. Make the notice reachable: email for office staff, team briefings and noticeboards for shift staff, a printed copy on request, other formats or languages on request, and a copy sent to anyone on leave.
9. Write the manager briefing line: two or three sentences a manager reads to the team, the question they're most likely to get with its answer, and who takes other questions.
10. List what else must change with the policy: the handbook, written statements or offer letters, the privacy notice if the use of data changes, the training matrix if training changes, posters.
11. Run the Quality checks and fix what fails.
12. Present the notice, the agreement line if needed, the manager briefing line and the Before you send list, then **Assumptions** and **Check before you use it**: the date, whether the term is contractual, any union or forum agreement, the link and the contacts.
13. Offer a .docx, a poster version for shift noticeboards, a reminder for staff who haven't confirmed, or the Mandatory Training Matrix if staff need training on the new policy.

## Output format

**Subject:** Change to [policy] from [weekday date]

Hi [everyone at site, or team name],

**What's changing:** From [weekday date], [one sentence].

| Before | From [date] |
| --- | --- |
| [old position] | [new position] |

**Why:** [one or two sentences]

**Who it applies to:** [sites, roles, states]

**What you need to do:** [action] by [date]. [Or: "Nothing, apart from confirming you've read this."]

**Read the full policy:** [link], or ask [role] for a printed copy at [location].

**Questions:** [role] at [contact].

**Please confirm you've read this by [date]:** [route for each group].

[Sender role]

**Agreement to a contract change** (contractual changes only; kept apart from the read confirmation)
"I agree that from [date] my [term] changes from [old] to [new]." [How to sign or confirm.] If you don't agree, [role] will meet you to talk it through before [date].

**Manager briefing line:** [two or three sentences]. Likely question: "[question]" Answer: "[answer]" Other questions to [role].

**Before you send** (for HR, not staff)

| Step | Rule and source | Done or flagged |
| --- | --- | --- |

The notice under [300] words; the briefing line under 80.

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `list_task_groups`, `create_note`, `create_task`,
`create_subtask` and `link_entities`. Tool names may carry a prefix. If
there is no such connector, skip this section silently and work exactly as
the rest of this skill says.

**When:** once the notice (or the corrected version, in a check job) has
been presented with the Assumptions and Check before you use it lists (step
12), and after the follow-up offer in step 13. If no step is flagged, offer
only the note. Skip it for the Try it example.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the policy change notice and for a task about
   the same work. If either exists, show it and offer to update or reuse it.
2. **Ask once, for both, before the first write,** in two or three lines:
   that you can save the policy change notice as a note and create one task
   with one subtask for each of the flagged Before you send steps, linked to
   the note; the space and group (`list_spaces`, `list_task_groups`; suggest
   one, let the user pick); and who will be able to see the note. A new note
   is private to the user unless the tool is told otherwise: say so, and
   offer to share it with the space if teammates should read it. The user
   may take one part and drop the other. If they already answered the
   AgentTask question for this job earlier in this session, use that answer
   and don't ask again. If they say no, go on without AgentTask and don't
   ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the policy change notice as delivered, and the open
   questions or next steps; write "None" if there are none.
4. **Create the task** (`create_task`, then `create_subtask` for each of the
   flagged Before you send steps, in the order and with the titles used in
   the policy change notice), with one sentence on the goal in its
   description, and link the note to it (`link_entities`). When reusing a
   task, add only the subtasks it lacks. If the note is private and the task
   is not, say so: teammates who open the task cannot read the note.
5. **Leave everything open.** Don't assign, start or close anything.
6. **Say what was saved, created and linked,** with codes or links.

Never put secrets, keys or private customer data in a note, task or comment.
This step changes nothing else in this skill: it comes after the skill's own
result and does not replace any file or message the skill asks for. If a
call to AgentTask fails, say so in one line and carry on.

## Try it

`examples/quellbrook-uk-change-notice-draft.md` and `examples/quellbrook-us-change-notice-draft.md` are draft change notices, with the facts behind them, from Quellbrook Foods, a fictional 700-person food maker with a factory and head office in Leicester, a distribution centre in Columbus, Ohio, a Chicago office and remote sales staff in five US states. Each has problems planted in it. When the user says "try it", "show me" or "use the example", ask whether they want the UK or the US example unless they've already said, then read that file, run the check job on it and list every problem you find before writing the corrected version. The answers are in `sample-data/answer-key.md` in the pack's GitHub repo (https://github.com/JordzPope/claude-skills-hr-compliance), outside this skill, so the user can check your work. Use the example's facts only for this; never carry them into a draft of the user's own case.

## Quality checks

- Every change in the notice has a specific effective date, written as a weekday and a date.
- The body has no legal jargon ("hereby", "pursuant to", "notwithstanding", "deemed", "sole discretion", clause or section numbers) and reads at about age 12.
- If a contractual term changes, the steps the rules file requires for that country are listed under Before you send and marked done or flagged, and nothing in the notice treats silence or continuing to work as agreement.
- Every group the change applies to has a way to read the full policy and a way to confirm, with a deadline, including staff without a work computer and anyone on leave.
- The notice says what staff need to do and by when, or says nothing is needed beyond confirming.
- The manager briefing line matches the notice and names who takes other questions.

## Guardrails

- The one rule for this pack: Claude drafts and checks the paperwork against the rules. A person confirms the law and makes every call about an employee. This notice explains a change. A person confirms the law, decides whether the change goes ahead, and talks to anyone who objects or whose situation is different.
- Personal data: the notice goes to groups and names nobody. Read confirmations and agreement forms are personal data; keep them in the HR record under UK GDPR and the Data Protection Act 2018 for UK staff, and under state privacy laws such as the CCPA for California employees. Follow your organisation's AI policy, and never paste passports, visas, National Insurance or Social Security numbers, medical information or bank details.
- Fairness: send the same notice, through routes that reach everyone it applies to, and give staff on leave the same notice and time to respond. Check whether the change falls harder on one group (part-time staff, night workers, disabled staff, people on family leave) under the Equality Act 2010 in the UK and Title VII and the ADA in the US, and offer adjustments to how people read and confirm it.
- Law: UK sources are legislation.gov.uk (Employment Rights Act 1996, section 4, on written statements of change), Acas guidance on changing an employment contract, the Code of Practice on dismissal and re-engagement, and GOV.UK. US sources are the DOL, the NLRB and the department of labor of each state where staff work. Check the current version. This is a draft and never legal advice; take advice from employment counsel before changing any contractual term, and whenever staff, a union or a staff forum object.
- No invented facts: dates, figures, reasons, links and contacts come from the user or stay as placeholders.
