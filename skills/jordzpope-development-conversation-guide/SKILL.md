---
name: development-conversation-guide
description: Drafts a manager's guide to a career or development conversation with one team member, built on the GROW coaching model (Goal, Reality, Options, Will), with an invitation, prep questions for the employee, open questions and timings for each stage, the promises to avoid and a short development plan to agree together. Use when a manager or HR business partner asks for a career conversation guide, development discussion questions, a career chat plan, GROW questions, how to talk to someone about their next step, or a personal development plan conversation.
---

> Modified by AgentTask on 2026-12-31: an optional AgentTask step was added. See AGENTTASK-CHANGES.md.

# Development Conversation Guide

Produces a guide a manager can follow in one sitting with one team member: how to set the conversation up, open questions for each stage of the GROW model, timings, the promises to avoid and a development plan to agree at the end. It gives a manager who has never run a career conversation a structure they can use on the day, and gives the HR business partner something to hand over.

## When to use

- "One of my shift planners wants to talk about her career. What do I ask?"
- "Write a career conversation guide my team leaders can use with their teams."
- "Give me GROW questions for a development chat."
- "I've jotted some notes for a development conversation. Can you turn them into something I can use?"
- "How do I talk to someone about their next step without promising them a promotion?"

This skill drafts only. Bring notes and Claude lists what in them would steer, mislead or put off the person, then drafts from them. Wrong tool for a conversation about performance concerns (use Difficult Conversation Prep or the Performance Improvement Plan) or for someone you think may leave (use the Stay Interview Guide).

## Inputs

Ask once for anything missing. Defaults in brackets.

1. **Essential:** the person's role, time in role, and anything they have already said about what they want, with when they said it. [nothing stated yet]
2. **Essential:** who holds the conversation. [their line manager]
3. Length and setting. [45 minutes, in work time, in a private room, during the person's normal hours]
4. Opportunities that really exist: projects, shadowing, mentoring, courses, budget. [placeholders for the manager to fill]
5. One person or a reusable guide for a team. [one person]

Never ask for the person's name, age, health, family circumstances or plans for children. If the notes include them, leave them out of the guide and say so.

## Steps

1. Read what the user has given, including attached notes, an appraisal summary or a role profile. This skill drafts only, so treat notes or an earlier guide as input: list every problem the Quality checks would catch in them, quoting where each sits and saying why it matters, then draft from them with each problem fixed or left as a visible placeholder.
2. Ask for missing essentials in one message, five questions at most, with the defaults shown. If the user says "just draft it", use the defaults and list them as assumptions.
3. Set the conversation up. Draft an invitation the manager sends at least [5] working days ahead: what the conversation is for, how long it takes, that it's about the person's development and separate from performance ratings and pay, and three prep questions for them to think about. Book it in work time, somewhere private, during the person's normal hours. On shift work, avoid the end of a shift.
4. Write the opening (about 2 minutes): the purpose, that the person does most of the talking, and what the manager will write down and who will see it.
5. Write the GROW questions, two to four per stage, each with a time:
   - **Goal:** what the person wants from their work in the next one to three years. The goal comes from them. If the manager already has a role in mind, hold it back until Options and offer it there as one possibility among others.
   - **Reality:** where they are now: the parts of the job they're best at, recent work they're proud of, what gets in the way. Ask for examples.
   - **Options:** ways to close the gap, using the 70-20-10 mix as a prompt: stretch work and projects in the job, learning from others through shadowing or mentoring, and formal training. Use only opportunities the user has confirmed exist; the rest stay as placeholders.
   - **Will:** what the person will do first and by when, what the manager will do, and how they'll both know it's working.
   Every question starts with what, how, which, when or "tell me". Rewrite any closed or leading question, and any question that names a role before the person has.
6. Write the "avoid saying" box. The manager makes no promise of a promotion, a pay rise, a specific job or a date for any of them, and gives no view on who will get roles in any planned change. Give a replacement line for when the person asks about a specific job: "If that role comes up, it'll go through our normal selection process, and I'll help you prepare for it." The manager also makes no assumption about what the person wants, or can manage, from their age, family, health, hours or anything else personal. They ask instead.
7. Write the "if the conversation turns" box: a complaint goes to the grievance procedure; health or wellbeing gets listened to, kept out of the notes and signposted to [support]; a request for different hours goes to the flexible working process; talk of leaving gets listened to, with the Stay Interview Guide as a follow-up.
8. Write the development plan the two of them fill in at the end: up to three actions, each SMART (specific, measurable, achievable, relevant, time-bound) with an owner and a date, at least one of them owned by the manager, and a follow-up date within [8] weeks.
9. Check the timings add up to the meeting length.
10. Run the Quality checks below and fix what fails.
11. Present the guide, then **Assumptions** and **Check before you use it**: that each opportunity exists and is open to the person, your policy on training funding and study time, and the right contact for wellbeing support.
12. Offer a .docx, a one-page version the manager can take into the room, or the Stay Interview Guide.

## Output format

**Development conversation guide: [role], with [manager role]**
[Date], [length], [place].

1. **Invitation** (send by [date]): four to six sentences, then three prep questions for the person.
2. **Before you start**: what you know (role, time in role, what they've said they want and when), the opportunities that exist [list], and the promises you won't make.
3. **Opening** ([2] min): three or four sentences the manager can say.
4. **The conversation**
   | Stage | Time | Questions | Listen for |
   | Goal | [10] min | | |
   | Reality | [12] min | | |
   | Options | [12] min | | |
   | Will | [6] min | | |
   | Close | [3] min | next steps and follow-up date | |
5. **Avoid saying**: each risky line with the line to use instead.
6. **If the conversation turns**: topic, what to do, who to involve.
7. **Development plan** (filled in together)
   | Action | 70-20-10 type | Owner | By when | How we'll know |
   Follow-up date: [date].

Two pages at most.

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `create_note` and `update_note`. Tool names may carry a
prefix. If there is no such connector, skip this section silently and work
exactly as the rest of this skill says.

**When:** once the guide has been presented with the Assumptions and Check
before you use it lists (step 11), and after the follow-up offer in step 12.
Skip it for the Try it example.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the development conversation guide. If there is
   one, offer to update it (`update_note`) instead of making a second one.
2. **Ask once, before the first write,** in two or three lines: that you can
   save the development conversation guide as a note, its title, the space
   (`list_spaces`; suggest one, let the user pick), and who will be able to
   see it. A new note is private to the user unless the tool is told
   otherwise: say so. If the user already answered the AgentTask question
   for this job earlier in this session, use that answer and don't ask
   again. If they say no, go on without AgentTask and don't ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the development conversation guide as delivered, and
   the open questions or next steps; write "None" if there are none.
4. **Say what was saved,** with its link.

Never put secrets, keys or private customer data in a note, task or comment.
This skill's results can hold personal, legal or financial details. Keep the
note private, and say so in your question. This step changes nothing else in
this skill: it comes after the skill's own result and does not replace any
file or message the skill asks for. If a call to AgentTask fails, say so in
one line and carry on.

## Try it

`examples/larkspur-career-chat-notes.md` is a depot operations manager's notes for a career conversation at Larkspur Freight, a fictional 600-person logistics firm, with problems planted in them. When the user says "try it", "show me" or "use the example", read that file, list every problem you find in the notes with where it sits and why it matters, then draft the guide from them with each problem fixed or left as a visible placeholder. The answers are in `sample-data/answer-key.md` in the pack's GitHub repo (github.com/JordzPope/claude-skills-hr-business-partners), outside this skill, so the user can check your work. Use the example's facts only for this; never carry them into a draft of the user's own case.

## Quality checks

- The invitation gives at least [5] working days' notice, states the purpose and length, keeps the conversation separate from pay and ratings, and books it in work time somewhere private.
- Every question is open, and none suggests an answer or names a role before the person has.
- The person's goal is left for them to state; nothing in the guide sets it for them in advance.
- No line promises a promotion, pay rise, specific role or date, or gives a view on who will get roles in a planned change.
- No line assumes what the person wants or can manage from their age, family, health, hours or other personal circumstances.
- Each GROW stage has two to four questions and a time, and the times add up to the meeting length.
- The development plan has up to three actions, each with an owner and a date, one or more owned by the manager, and a follow-up date.

## Guardrails

- The one rule for this pack: Claude drafts and checks the paperwork; a person hears the employee out and makes every decision about them. Claude drafts this guide. The manager holds the conversation, listens, and agrees each action with the person, and decisions about roles, pay and training budgets stay with the people who own them.
- Work with the person's role, never their name. Follow your organisation's AI policy before pasting appraisal notes, and keep health and family details out of the guide and the notes.
- Development and promotion chances must be open to everyone on the same terms. Never infer or mention protected characteristics, check the wording for assumptions about who wants what, and use the same guide for everyone in the same role.
- The Equality Act 2010 covers access to training, promotion and transfer. Requests for different hours follow the statutory flexible working process; check the current rules on GOV.UK. Complaints follow your grievance procedure and the Acas Code of Practice on disciplinary and grievance procedures; check which version of the Code is in force. This is a draft guide, never legal advice.
- Opportunities, budgets, dates and quotes from the person come from the user or stay as placeholders.
