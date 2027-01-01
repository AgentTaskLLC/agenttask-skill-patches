---
name: employee-faq
description: Drafts or checks a plain-English employee FAQ for the first week of a UK workplace change such as a restructure, redundancy consultation, relocation, new shift pattern or new system, answering what people ask about their job, pay, hours, place of work, timing, meetings and support, with every answer traced to what's been decided. Use when an HR business partner asks for an employee FAQ, change FAQs, questions and answers for staff, a Q&A to go with an announcement, an intranet FAQ page, or a check of FAQs before they go out.
---

> Modified by AgentTask on 2026-12-31: an optional AgentTask step was added. See AGENTTASK-CHANGES.md.

# Employee FAQ

Produces the FAQ people read in the first week of a change: the questions they actually ask, answered in plain English, with each answer resting on something that's been decided or saying honestly that it hasn't. Or checks an FAQ someone has drafted. It gets HR's answers out in the first week, before rumour supplies its own.

## When to use

- "We announce the hub on Tuesday. Write the FAQ for the intranet."
- "Turn this consultation pack into questions and answers for staff."
- "What will people ask about the new shift pattern?"
- "Check these FAQs before they go out."
- "This FAQ is full of HR speak. Make it readable."

Wrong tool for what managers say face to face (use Manager Briefing Pack), or for one person's situation, which belongs in their own meeting.

## Inputs

Ask once for anything missing. Defaults in brackets.

1. **Essential:** the confirmed facts: what's been announced, what's decided, what's a proposal, and the dates. [taken from an attached change brief or announcement]
2. **Essential:** who the FAQ is for, by role, site and shift. [everyone in the affected teams]
3. What isn't decided yet, and when it will be. [a placeholder date for each]
4. Policy facts that may come up: notice, redundancy pay, relocation, companions at meetings. [placeholders until you confirm them]
5. Where people go for help: HR contact, union, employee assistance programme (EAP), drop-ins. [placeholders]

Never ask for names, health details, protected characteristics or anyone's personal circumstances. The FAQ answers for groups; individual questions go to individual meetings.

## Steps

1. Read what the user has given, including any attached brief or draft. If they've given an existing FAQ, this is a check job: run the Quality checks on it, list every problem with where it sits and why it matters, then write a corrected FAQ.
2. Ask for missing essentials in one message, five questions at most, with the defaults shown. If they say "just draft it", use the defaults and list them as assumptions.
3. Build the question set in the order people ask in week one: What's happening and why? Am I affected? Is my job at risk? Will my pay or hours change? Will I have to work somewhere else? Is this decided, or can I have a say? What happens next, and when? Can I bring someone to meetings? Who can I talk to, and what support is there? When will we hear more? Then add questions specific to this change (travel to a new site, training on a new system, the union's part) and any the user has heard on the floor.
4. Answer each question from the confirmed facts only. For your own check, note which fact each answer rests on. Where something isn't decided, say so, say whether it's part of consultation, and give the date it'll be known or a placeholder. A plain "we don't know yet, and we'll tell you by [date]" keeps people's trust.
5. For legal and policy entitlements, quote the user's policy or point to GOV.UK, and list each one under **Check before you use it**. Statutory redundancy pay, for example, needs two years' continuous service; notice and anything above statutory come from the contract and policy.
6. Write in plain English, at about reading age 12: short sentences, "you" and "we", active verbs. Explain or remove every acronym and HR term (section 188, HR1, selection pool, suitable alternative employment, redeployment, trial period, TUPE). Keep each answer under 80 words and link to the detail.
7. Keep the tone level. Acknowledge once, near the top, that change is unsettling, then answer plainly. Leave out selling language such as "exciting opportunity" for people whose jobs are at risk.
8. End with "Where do I send a question that isn't here?" and a route, so new questions reach HR and the next version.
9. Run the Quality checks and fix what fails.
10. Present the FAQ, then **Assumptions** and **Check before you use it** (each answer against the brief, each entitlement against the policy or GOV.UK, every date and contact).
11. Offer a .docx, an intranet version, a version for a second group (such as drivers), or the Manager Briefing Pack skill so managers give the same answers.

## Output format

**[Change name]: your questions answered**
For [roles, sites, shifts]. Version [n], [date]. Next update: [date].

One line acknowledging the change is unsettling and saying where to ask questions.

Then each question as a heading, in the step 3 order, with its answer beneath:

**[Question in the employee's words]**
[Answer, under 80 words, plain English. Undecided points say so, with a date or placeholder.]

Close with:
- **Who can I talk to?** [line manager, HR contact, union rep, EAP, with how to reach each]
- **Where do I send a question that isn't here?** [route]

Two pages at most. No tables in the employee version.

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `create_note` and `update_note`. Tool names may carry a
prefix. If there is no such connector, skip this section silently and work
exactly as the rest of this skill says.

**When:** once the FAQ (or the corrected version, in a check job) has been
presented with the Assumptions and Check before you use it lists (step 10),
and after the follow-up offer in step 11. Skip it for the Try it example.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the employee FAQ. If there is one, offer to
   update it (`update_note`) instead of making a second one.
2. **Ask once, before the first write,** in two or three lines: that you can
   save the employee FAQ as a note, its title, the space (`list_spaces`;
   suggest one, let the user pick), and who will be able to see it. A new
   note is private to the user unless the tool is told otherwise: say so. If
   the user already answered the AgentTask question for this job earlier in
   this session, use that answer and don't ask again. If they say no, go on
   without AgentTask and don't ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the employee FAQ as delivered, and the open questions
   or next steps; write "None" if there are none.
4. **Say what was saved,** with its link.

Never put secrets, keys or private customer data in a note, task or comment.
This skill's results can hold personal, legal or financial details. Keep the
note private, and say so in your question. This step changes nothing else in
this skill: it comes after the skill's own result and does not replace any
file or message the skill asks for. If a call to AgentTask fails, say so in
one line and carry on.

## Try it

`examples/larkspur-hub-faq-draft.md` is a draft FAQ from Larkspur Freight, a fictional 600-person logistics firm, for its transport planning hub proposal, with the confirmed facts at the top and problems planted in the answers. When the user says "try it", "show me" or "use the example", read that file, run the check job on it and list every problem you find before rewriting the FAQ. The answers are in `sample-data/answer-key.md` in the pack's GitHub repo (github.com/JordzPope/claude-skills-hr-business-partners), outside this skill, so the user can check your work. Use the example's facts only for this; never carry them into a draft of the user's own case.

## Quality checks

- Every answer rests on a confirmed fact, the policy or GOV.UK, and none adds a figure, date or promise the source doesn't contain.
- Anything not yet decided says so, with when it will be known or a placeholder.
- The core week-one questions are all answered, including "Who can I talk to, and what support is there?" with a named route.
- Every legal or policy entitlement matches the policy or GOV.UK and is listed for checking.
- No answer uses an unexplained acronym or HR term, and every answer is under 80 words.
- No answer promises an outcome on jobs, pay, place of work or selection that consultation hasn't settled, and no names or personal circumstances appear.

## Guardrails

- The one rule for this pack: Claude drafts and checks the paperwork. A person hears the employee out and makes every decision about them. This FAQ explains a proposal and the process. Answers about any one person come from a person, in that person's own meeting.
- Personal data: roles, sites and shifts only. Follow your organisation's AI policy before pasting in a brief, and take names out first.
- Fairness: every group reads the same facts. Never infer or mention protected characteristics, and check the wording for anything that excludes people, such as assuming everyone drives or works full time.
- Law: entitlements come from the Employment Rights Act 1996, redundancy consultation duties from the Trade Union and Labour Relations (Consolidation) Act 1992, and the Employment Rights Act 2025 changes now coming in. Check GOV.UK and Acas guidance for the current position. This is a draft, never legal advice.
- No invented facts: figures, dates, policy terms and contacts come from the user or stay as placeholders.
