---
name: stay-interview-guide
description: Drafts a stay interview guide for a manager, covering who to invite by role, the invitation, open questions about what keeps people and what might make them leave, how to listen without promising, what to record and a dated follow-up plan, with no rating or ranking of anyone's flight risk. Use when a manager or HR business partner asks for stay interview questions, a stay conversation guide, a retention conversation plan, how to keep good people, how to find out why people stay, or what to ask staff before they start looking elsewhere.
---

> Modified by AgentTask on 2026-12-31: an optional AgentTask step was added. See AGENTTASK-CHANGES.md.

# Stay Interview Guide

Produces a guide for a manager running stay interviews with a group they want to keep: who to invite, the invitation, open questions, how to listen, what to write down and a dated follow-up plan. It finds out what keeps people while there's still time to act on it, and it never rates or ranks anyone's likelihood of leaving.

## When to use

- "We keep losing HGV drivers to agencies. What should I ask the ones who are still here?"
- "Write stay interview questions for my team leaders to use."
- "I want to talk to my best people before they start looking. How do I go about it?"
- "Here are my notes for retention chats with the drivers. Make them into a proper guide."

This skill drafts only. Bring notes and Claude lists what in them would make the conversations unfair, unhelpful or risky, then drafts from them. Wrong tool for exit interviews, counter-offers or deciding who might leave: it never produces a flight-risk list. For a conversation about someone's next step, use the Development Conversation Guide.

## Inputs

Ask once for anything missing. Defaults in brackets.

1. **Essential:** the group to invite, by role and site, and the written criteria that define it. [everyone in one role at one site]
2. **Essential:** why now, in a sentence: the turnover, the pressure or the change behind it. [general retention]
3. Who holds the conversations. [each person's own line manager]
4. Timing and length. [30 minutes each, in work time, over 4 weeks, away from any pay review or consultation period]
5. What the manager can act on alone, and who owns the rest (pay, rotas, equipment, training). [placeholders for the user to fill]

Never ask for names, ratings of how likely anyone is to leave, health, age, family or other personal circumstances. If the notes include them, leave them out of the guide and say so.

## Steps

1. Read what the user has given, including attached notes, turnover figures or exit interview themes. This skill drafts only, so treat notes or an earlier guide as input: list every problem the Quality checks would catch in them, quoting where each sits and saying why it matters, then draft from them with each problem fixed or left as a visible placeholder.
2. Ask for missing essentials in one message, five questions at most, with the defaults shown. If the user says "just draft it", use the defaults and list them as assumptions.
3. Define who's invited by role and written criteria, such as "every HGV driver at the depot with [6] months' service or more", and offer the conversation to everyone who meets them. If the notes pick individuals or leave people out, replace the list with the criteria and say why: a stay interview offered to some and withheld from others sends a message, and leaving people out for a personal reason such as age can be discriminatory. If the group is in a live consultation, pay negotiation or formal process, advise pausing and talking to HR first.
4. Draft the invitation: what the conversation is (a chance to talk about what keeps them and what could be better), 30 minutes in work time, what gets written down and who sees it, and that they can say no.
5. Write five to seven open questions in this order:
   - what's good: "What do you look forward to when you come in?" "What keeps you here?"
   - what's hard: "What frustrates you about the job?" "When did you last think about leaving, and what prompted it?"
   - what would change things: "What might tempt you away?" "What's one thing I could change that would make your job better?"
   - what they want: "What would you like to learn or do more of?" "How do you like to be thanked for good work?"
   Add a probe for each ("Tell me more about that", "What would that look like?"). Rewrite any leading or yes-or-no question.
6. Write the listening rules: the person talks for most of the time; the manager doesn't argue or defend; notes record what the person said in their words; every request gets "I'll take that away and come back to you by [date]". The manager makes no promise of pay, promotion, a role, a shift or a rota change in the room. Where a request needs someone else's decision, or consultation with a recognised trade union (rotas, shift patterns, pay), name the owner and the process.
7. Write the "if something serious comes up" box: a complaint goes to the grievance procedure; harassment gets acted on that day under your harassment policy; health or wellbeing gets listened to, kept out of the notes and signposted to [support]; a request for different hours goes to the flexible working process; a pay concern goes to the pay review route, applied the same way for everyone.
8. Set what gets recorded: one short note per conversation with what the person said and the actions agreed, stored under [policy]. No rating, score, colour, ranking or label of how likely the person is to leave appears on the note or anywhere else. Report themes to the HR business partner only in aggregate, and only where [3] or more people raised them, so no one can be identified.
9. Build the follow-up plan: each action with an owner and a date, a date to go back to every person within [2] weeks even when the answer is no, and the group themes with an owner each.
10. Run the Quality checks below and fix what fails.
11. Present the guide, then **Assumptions** and **Check before you use it**: the invitation criteria, what the manager is allowed to change alone, whether any change needs the union, and where the notes are kept.
12. Offer a .docx, a one-page version for the managers holding the conversations, or the Development Conversation Guide for anyone who wants to talk about their next step.

## Output format

**Stay interview guide: [group], [site]**
Run by [roles], [dates]. [30] minutes each, in work time.

1. **Who's invited**: criteria [criteria]; number [number]; offered to everyone who meets them.
2. **Invitation**: four to six sentences.
3. **Questions**
   | # | Question | Probe | Time |
4. **How to listen**: four to six rules, and the line to use in place of a promise.
5. **If something serious comes up**
   | Topic | What to do | Who to involve |
6. **Conversation note** (one per person): what they value; what frustrates them; what would make them stay; what they'd like to learn; actions agreed; date to come back.
7. **Follow-up plan**
   | Action | Raised by (number of people) | Owner | Due | Date fed back |
8. **Themes for the HR business partner**: themes raised by [3] or more people, with counts only.

Two pages at most, excluding the notes.

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `create_note` and `update_note`. Tool names may carry a
prefix. If there is no such connector, skip this section silently and work
exactly as the rest of this skill says.

**When:** once the guide has been presented with the Assumptions and Check
before you use it lists (step 11), and after the follow-up offer in step 12.
Save only the guide, never the notes of individual conversations. Skip it
for the Try it example.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the stay interview guide. If there is one,
   offer to update it (`update_note`) instead of making a second one.
2. **Ask once, before the first write,** in two or three lines: that you can
   save the stay interview guide as a note, its title, the space
   (`list_spaces`; suggest one, let the user pick), and who will be able to
   see it. A new note is private to the user unless the tool is told
   otherwise: say so. If the user already answered the AgentTask question
   for this job earlier in this session, use that answer and don't ask
   again. If they say no, go on without AgentTask and don't ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the stay interview guide as delivered, and the open
   questions or next steps; write "None" if there are none.
4. **Say what was saved,** with its link.

Never put secrets, keys or private customer data in a note, task or comment.
This skill's results can hold personal, legal or financial details. Keep the
note private, and say so in your question. This step changes nothing else in
this skill: it comes after the skill's own result and does not replace any
file or message the skill asks for. If a call to AgentTask fails, say so in
one line and carry on.

## Try it

`examples/larkspur-driver-retention-notes.md` is a depot general manager's notes for stay interviews with HGV drivers at Larkspur Freight, a fictional 600-person logistics firm, with problems planted in them. When the user says "try it", "show me" or "use the example", read that file, list every problem you find in the notes with where it sits and why it matters, then draft the guide from them with each problem fixed or left as a visible placeholder. The answers are in `sample-data/answer-key.md` in the pack's GitHub repo (github.com/JordzPope/claude-skills-hr-business-partners), outside this skill, so the user can check your work. Use the example's facts only for this; never carry them into a draft of the user's own case.

## Quality checks

- No question, note field, list or follow-up item rates, scores, colours, ranks or labels anyone's likelihood of leaving.
- Invitations go to everyone who meets written role-based criteria, and no one is left out for age, health, family or any other personal reason.
- Every question is open, and none is leading or answerable with yes or no.
- The guide holds no promise of pay, promotion, a role, a shift or a rota change; each such request has a named owner and process.
- Every action has an owner and a date, and every person gets a date to hear back within [2] weeks.
- Notes hold what the person said and the actions agreed, with no health details or protected characteristics, and themes are reported only where [3] or more people raised them.
- The guide gives a route for complaints, harassment, health and requests for different hours.

## Guardrails

- The one rule for this pack: Claude drafts and checks the paperwork; a person hears the employee out and makes every decision about them. Claude drafts this guide and the follow-up plan. The manager hears each person out, and the people who own pay, rotas and roles decide any change through the normal process.
- Work with roles, never names. Follow your organisation's AI policy before pasting notes from the conversations, and keep health and family details out of them.
- Invite by the same criteria and ask everyone the same questions. Anything offered afterwards, such as a pay or rota change, goes to everyone in the same position on the same basis. Never infer or mention protected characteristics.
- The Equality Act 2010, including its equal pay rules, applies to who you invite and to anything you offer afterwards. Where a trade union is recognised, changes to collectively agreed terms such as rotas may need to go through it. Complaints follow your grievance procedure and the Acas Code of Practice on disciplinary and grievance procedures; check which version is in force. Flexible working requests and the duty to take all reasonable steps to prevent sexual harassment (from 30 October 2026) are on GOV.UK; check the current position there. This is a draft guide, never legal advice.
- Turnover figures, dates and anything the person said come from the user or stay as placeholders.
