---
name: difficult-conversation-prep
description: Drafts a plan for one hard conversation at work using the SBI model (situation, behaviour, impact), with an opening, the points to raise, open questions that hear the employee out, likely reactions with a response to each, and how to close and follow up. Use when a manager or HR business partner asks to prepare for a difficult conversation, plan a tough conversation, give hard feedback, raise a performance or behaviour concern informally, script what to say to an employee, or turn rough notes into a conversation plan.
---

> Modified by AgentTask on 2026-12-31: an optional AgentTask step was added. See AGENTTASK-CHANGES.md.

# Difficult Conversation Prep

Produces a one-page plan a manager takes into a hard conversation: the purpose, each point framed as situation, behaviour and impact, the questions that let the employee give their side, the reactions to expect with what to say, and how to close. It turns a manager's rough notes into something fair to say out loud.

## When to use

- "I need to talk to one of my team leaders about how he speaks to the operatives, and I'm dreading it."
- "Help me give feedback to a planner who keeps missing the 4pm cut-off."
- "Here are my notes for Friday's chat. Can you turn them into a plan?"
- "How do I raise personal hygiene with someone on the shift without humiliating them?"
- "What do I say if she gets upset or says it isn't her fault?"

This skill drafts only. Bring rough notes or a first attempt and it lists what needs fixing before it drafts; there's no separate check job. Wrong tool for formal meetings: a disciplinary or capability hearing needs your procedure and the Hearing Invitation Letter skill, and a gap that continues after the conversation needs the Performance Improvement Plan skill.

## Inputs

Ask once for anything missing. Defaults in brackets.

1. **Essential:** what's happened: the facts, with dates and places where you have them, using roles only. [dates left as placeholders]
2. **Essential:** what you want to come out of the conversation. [an agreed change and a date to follow up]
3. Who's having the conversation, and where. [the line manager, one to one, in a private room]
4. Whether this has been raised before, and when. [first time it's been raised]
5. Anything that could make it harder: a recent change, a complaint, history between you. [nothing known]

Never ask for names, health details or protected characteristics, and never guess at them. If the notes include them, work with roles and say you've done so.

## Steps

1. Read what the user has given, including any notes, emails or first-attempt plan. Read them for the problems the Quality checks look for: labels where behaviour should be, missing dates, second-hand reports stated as fact, guesses about someone's age, health or personal life, and a sanction slipped into an informal chat. List each problem, where it sits and why it matters, then draft from the notes with each one fixed or left as a visible placeholder.
2. Ask for missing essentials in one message, five questions at most, showing the defaults. If they say "just draft it", use the defaults and list them as assumptions.
3. Check this is the right conversation. If the notes describe possible gross misconduct, harassment, a safeguarding risk or a whistleblowing concern, stop: that needs HR advice and an investigation (the Investigation Plan skill) before anyone talks to the employee about it. If the manager wants to give a warning, that's formal action under the disciplinary or capability procedure, with its own invitation and right to be accompanied. Take it out of this plan and say why.
4. Write the purpose in one sentence and the outcome the manager wants in one more. Keep to three points at most. If the notes list more, keep the ones with the clearest evidence and the most effect on the work, and park the rest.
5. Frame each point with SBI, the situation, behaviour, impact feedback model from the Center for Creative Leadership:
   - **Situation:** when and where, as exactly as the notes allow ("at the 6am handover on Tuesday 6 October, in the goods-in office").
   - **Behaviour:** what the person said or did, as a camera would have recorded it. Replace each label ("lazy", "rude", "doesn't care") with the act behind it, or leave a placeholder for the manager to fill.
   - **Impact:** the effect on the work, the team or customers, and on the manager, stated plainly and in proportion.
   Anything the manager didn't see is marked "reported by [role]" and checked before the meeting, or left out.
6. Write the opening: two or three sentences that say why you're meeting, said within the first minute. Then the points, one at a time, each followed by a pause and an open question.
7. Write the questions that hear the employee out: "How do you see it?", "What was happening for you that day?", "What would help?". The manager listens before moving to next steps, and the plan leaves room for the employee's account to change the picture.
8. Build the likely reactions table. Cover at least: disagrees with the facts; gets angry; gets upset or goes quiet; points at someone else or raises a complaint; mentions a health, personal or caring matter; asks to bring a trade union rep or colleague. For each, give what it might sound like and a calm response that promises nothing and decides nothing. For a disclosure: thank them, don't probe, say you'll take advice on support and come back to them, and pause the point it affects. For a complaint: note it and say it will be handled separately under the grievance procedure.
9. Write the close: what each person will do, by when, the follow-up date, and that the manager will send a short note of what was agreed. The note records an informal discussion and carries no sanction.
10. Add an "Avoid saying" list drawn from the notes: comparisons with named colleagues, promises about pay, roles or confidentiality the manager can't keep, threats, and any comment on age, health, family or personal life.
11. Run the Quality checks and fix what fails.
12. Present the plan, then **Assumptions** and **Check before you use it**: the dates and facts; whether second-hand reports have been checked; whether your policy allows a companion at an informal meeting; whether there's an employee assistance programme to mention.
13. Offer a .docx, a one-page prompt card for the meeting, or the Performance Improvement Plan skill if the issue continues past the follow-up date.

## Output format

**Conversation plan: [topic in plain words]**

[Manager role] with [employee role], [date, time, place]. Informal one-to-one.

1. **Purpose**: [one sentence]. **Outcome I want**: [one sentence].
2. **Opening** (within the first minute): [two or three sentences].
3. **Points to raise**

   | # | Situation (when, where) | Behaviour (what was said or done) | Impact (on work, team, customers) | Question to ask |
   | --- | --- | --- | --- | --- |

4. **Hearing them out**: [three to five open questions], with space to note their account.
5. **Likely reactions**

   | Reaction | What it might sound like | How to respond |
   | --- | --- | --- |

6. **Close**: actions for each person and by when; follow-up date [date]; note of what was agreed sent by [date].
7. **Avoid saying**: [three to five items drawn from the notes].
8. **Parked or to check first**: points left out, second-hand reports to check, anything that needs HR advice.

One page, plus the reactions table.

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `create_note` and `update_note`. Tool names may carry a
prefix. If there is no such connector, skip this section silently and work
exactly as the rest of this skill says.

**When:** once the conversation plan has been presented with the Assumptions
and Check before you use it lists (step 12), and after the follow-up offer
in step 13. If step 3 stopped the work because HR advice or an investigation
is needed, there is no plan to save. Skip it for the Try it example.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the conversation plan. If there is one, offer
   to update it (`update_note`) instead of making a second one.
2. **Ask once, before the first write,** in two or three lines: that you can
   save the conversation plan as a note, its title, the space
   (`list_spaces`; suggest one, let the user pick), and who will be able to
   see it. A new note is private to the user unless the tool is told
   otherwise: say so. If the user already answered the AgentTask question
   for this job earlier in this session, use that answer and don't ask
   again. If they say no, go on without AgentTask and don't ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the conversation plan as delivered, and the open
   questions or next steps; write "None" if there are none.
4. **Say what was saved,** with its link.

Never put secrets, keys or private customer data in a note, task or comment.
This skill's results can hold personal, legal or financial details. Keep the
note private, and say so in your question. This step changes nothing else in
this skill: it comes after the skill's own result and does not replace any
file or message the skill asks for. If a call to AgentTask fails, say so in
one line and carry on.

## Try it

`examples/larkspur-conversation-notes.md` holds a day-shift team leader's rough notes for a conversation with a warehouse operative at the Derby depot of Larkspur Freight, a fictional 600-person logistics firm, with problems planted in them. When the user says "try it", "show me" or "use the example", read that file, list every problem you find in the notes, then draft the conversation plan from them with each problem fixed or left as a visible placeholder. The answers are in `sample-data/answer-key.md` in the pack's GitHub repo (github.com/JordzPope/claude-skills-hr-business-partners), outside this skill, so the user can check your work. Use the example's facts only for this; never carry them into a draft of the user's own case.

## Quality checks

- Every point has all three SBI parts, and the behaviour describes what was said or done, with no labels, guessed motives, "always" or "never".
- Every situation has a date and place, or a visible placeholder for one.
- Anything the manager didn't see is marked as reported, with the source role, and listed to check before the meeting.
- No point mentions or hints at age, health, family, personal life or any other protected characteristic.
- The plan has at least two open questions for the employee's side, placed before any next step is agreed.
- No warning, sanction or outcome is decided or announced; anything formal is moved out to the right procedure.
- The reactions table covers disagreement, upset or anger, and a disclosure of a health or personal matter, each with a response that promises and decides nothing.

## Guardrails

- The one rule for this pack: Claude drafts and checks the paperwork. A person hears the employee out and makes every decision about them. This plan prepares the manager to raise a concern and then listen; what happens next is the manager's decision, made after hearing the employee's side.
- Work with roles, never names. Follow your organisation's AI policy before adding detail about a real person.
- Raise only what the manager would raise with anyone else in the same role, against the same standard. Never infer or mention protected characteristics, and check the wording for age-coded, gendered or other loaded language.
- Law: Acas guidance encourages handling minor conduct and performance concerns informally first (acas.org.uk). If formal action may follow, the Acas Code of Practice on disciplinary and grievance procedures applies; Acas consulted on a revised Code in 2026, so check which version is in force. The Equality Act 2010 applies to everything said in the room. This is a draft to adapt, and it is not legal advice; take HR or legal advice on anything contentious.
- Facts, dates and quotes come from the user or stay as placeholders.
