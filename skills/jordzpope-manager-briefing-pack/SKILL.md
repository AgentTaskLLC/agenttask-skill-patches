---
name: manager-briefing-pack
description: Drafts a briefing pack for UK line managers before a restructure, redundancy proposal, relocation, new shift pattern or other change is announced, with when they may speak, talking points, the questions their teams will ask and what to answer, the promises managers must avoid during consultation, and what to pass to HR. Use when an HR business partner asks for a manager briefing pack, manager talking points, a cascade brief, a managers' Q&A, a line manager script for a change announcement, or what managers should and shouldn't say during consultation.
---

> Modified by AgentTask on 2026-12-31: an optional AgentTask step was added. See AGENTTASK-CHANGES.md.

# Manager Briefing Pack

Produces the pack a line manager reads before their team hears about a change: when they may speak, what's decided and what isn't, talking points they can say aloud, the questions people will ask with answers they can give, and the promises to avoid. It gives every manager the same answers, so a team on nights hears what the day shift heard.

## When to use

- "Our team leaders brief their shifts about the hub on Tuesday. Write them a pack."
- "Turn the director's notes into talking points for managers."
- "What will people ask, and what should managers say?"
- "Managers need to know what they can't promise during consultation."

Draft only: this skill writes the pack from your notes and lists the problems in those notes as it goes. To check the written answers employees will read, use Employee FAQ; to map who's affected first, use Change Impact Assessment.

## Inputs

Ask once for anything missing. Defaults in brackets.

1. **Essential:** what's being announced, and for each part whether it's decided or a proposal open to consultation.
2. **Essential:** when managers may first speak about it, and who announces it before them. [managers speak only after the leader's announcement, the same day]
3. Which managers the pack is for, and the teams they lead by role, site and shift. [line managers of every affected team]
4. Known dates: consultation start, next update, go-live. [placeholders]
5. Support on offer: employee assistance programme (EAP), HR drop-ins, union contacts. [EAP and HR drop-ins, contacts as placeholders]

Never ask for names, health details, protected characteristics or guesses about what anyone will want. If the notes include names or guesses about individuals, replace names with roles, remove the guesses and say so.

## Steps

1. Read the notes, emails or brief the user has given, including attachments. List every problem in them before drafting: an essential that's missing, a name where a role belongs, an individual's situation that belongs in a private conversation, a proposal presented as decided, a promise, and any assumption about what a person or group will want because of age, family, health or other personal circumstances. Then draft from the notes with each problem fixed or left as a visible placeholder.
2. Ask for missing essentials in one message, five questions at most, with the defaults shown. If the user says "just draft it", use the defaults and list them as assumptions.
3. Sort every fact into three columns: decided, proposed (open to consultation), not yet known. Treat anything about who's affected, selection, pay, location and timing as proposed or not yet known unless the user confirms it's decided.
4. Write the timing block: when the manager may first speak, the announcement they follow, when they meet their team, and the date of the next update. Before that moment, managers say nothing about it, including to people who ask.
5. Write five to eight talking points in the order a team should hear them. Open with what's happening and why, in two sentences. Then say what may end or change for people before what's new: Bridges' transition model shows people need to let go of what's ending before they can hear what's next. Then what happens next and when, and where to get support. Write sentences a manager can say aloud.
6. Write 10 to 15 likely questions in the team's words, covering jobs, pay, place of work and travel, shifts, selection, timing, who decides, the union's part, support, and "what do I tell my family?". Answer each with what the manager can say. Where the answer isn't known: "That isn't decided yet. It's part of the consultation, and we expect to know by [date]." Mark the questions the manager must pass to HR.
7. Write the promises to avoid, with a safe line beside each: "Your job's safe", "Nobody will be made redundant", "You'll definitely get a role", "The package will be enhanced", "It's already decided", "Between you and me". Explain in one line why: during consultation, a manager's promise can be taken as the employer's commitment, and "it's decided" can be taken as proof the outcome was settled before consultation began.
8. Write the manager's actions: log every question and send it to HR by [day]; pass on anyone who's distressed to HR and the EAP without writing down health details; keep one-to-ones private; say nothing about any individual to the group; keep the change out of team messaging groups.
9. Add a short section for the managers themselves: their own role may be affected, and the same support is open to them.
10. Run the Quality checks and fix what fails.
11. Present the problems found in the notes, then the pack, then **Assumptions** and **Check before you use it** (the announcement time, which parts are decided, the union's involvement, the support contacts, every date).
12. Offer a .docx, a one-page version for team leaders, or the Employee FAQ skill so the written answers match what managers say.

## Output format

**Manager briefing pack: [change name]**
For [manager roles]. Confidential until [date and time of the announcement].

1. **Timing**: when you can speak, what comes before you, your team meeting, the next update.
2. **What's decided, proposed and not yet known**
   | Decided | Proposed (open to consultation) | Not yet known |
3. **Talking points**: five to eight sentences to say aloud.
4. **Likely questions**
   | Question | What you can say | Pass to HR? |
5. **Promises to avoid**
   | Don't say | Say instead |
6. **Your actions**: logging questions, passing people on, privacy.
7. **Support**: for your team, and for you.

Two pages at most. Plain English throughout.

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `create_note` and `update_note`. Tool names may carry a
prefix. If there is no such connector, skip this section silently and work
exactly as the rest of this skill says.

**When:** once the briefing pack has been presented with the Assumptions and
Check before you use it lists (step 11), and after the follow-up offer in
step 12. The pack is confidential until the announcement, so the note must
stay private until then. Skip it for the Try it example.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the manager briefing pack. If there is one,
   offer to update it (`update_note`) instead of making a second one.
2. **Ask once, before the first write,** in two or three lines: that you can
   save the manager briefing pack as a note, its title, the space
   (`list_spaces`; suggest one, let the user pick), and who will be able to
   see it. A new note is private to the user unless the tool is told
   otherwise: say so. If the user already answered the AgentTask question
   for this job earlier in this session, use that answer and don't ask
   again. If they say no, go on without AgentTask and don't ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the manager briefing pack as delivered, and the open
   questions or next steps; write "None" if there are none.
4. **Say what was saved,** with its link.

Never put secrets, keys or private customer data in a note, task or comment.
This skill's results can hold personal, legal or financial details. Keep the
note private, and say so in your question. This step changes nothing else in
this skill: it comes after the skill's own result and does not replace any
file or message the skill asks for. If a call to AgentTask fails, say so in
one line and carry on.

## Try it

`examples/larkspur-hub-briefing-notes.md` is an operations director's email of notes for a briefing pack at Larkspur Freight, a fictional 600-person logistics firm, with problems planted in it. When the user says "try it", "show me" or "use the example", read that file, list every problem you find in the notes, then draft the pack from them with each problem fixed or left as a visible placeholder. The answers are in `sample-data/answer-key.md` in the pack's GitHub repo (github.com/JordzPope/claude-skills-hr-business-partners), outside this skill, so the user can check your work. Use the example's facts only for this; never carry them into a draft of the user's own case.

## Quality checks

- The pack states the date and time managers may first speak, or shows a visible placeholder for it, and says what to do before then.
- Every talking point and answer is worded as decided, proposed or not yet known, and nothing proposed reads as decided.
- No talking point or answer promises anything about jobs, pay, place of work or selection that consultation hasn't settled.
- Every likely question has an answer the manager can say, or a "not decided yet" line with a date or placeholder.
- No names appear, no individual's situation is discussed, and no line assumes what a person or group wants because of age, family, health or any other personal circumstance.
- Support is named for the team and for managers, with how to reach it or a placeholder.

## Guardrails

- The one rule for this pack: Claude drafts and checks the paperwork. A person hears the employee out and makes every decision about them. This pack prepares managers to listen and to answer consistently. Decisions about anyone's job come after consultation, made by people, and each person's concerns are heard one to one.
- Personal data: roles, sites and shifts only. Follow your organisation's AI policy, and take names out of notes before pasting them in.
- Fairness: every team gets the same facts and the same answers. Never infer or mention protected characteristics, and strike any guess about who will want redundancy, relocation or a new role. Those choices belong to each person.
- Law: what managers say counts as part of the employer's consultation under the Trade Union and Labour Relations (Consolidation) Act 1992 and the fairness rules in the Employment Rights Act 1996. Check Acas guidance on redundancy and managing change, and GOV.UK, for the current position. This is a draft, never legal advice.
- No invented facts: dates, figures, support details and decisions come from the user or stay as placeholders.
