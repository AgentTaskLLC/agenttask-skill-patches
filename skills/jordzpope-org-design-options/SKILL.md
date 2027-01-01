---
name: org-design-options
description: Drafts two or three options for structuring a team, department or function, each with its organising logic, roles and reporting lines, spans and layers, costs, risks and people implications, plus a comparison of the trade-offs against agreed design criteria. Use when an HR business partner or leader asks for org design options, structure options, ways to restructure a team, alternative org charts, a hub versus site comparison, options to remove a management layer, or a pros and cons paper so leadership can choose a new structure.
---

> Modified by AgentTask on 2026-12-31: an optional AgentTask step was added. See AGENTTASK-CHANGES.md.

# Org Design Options

Produces two or three structure options for one team or function, each written out with what it costs, what it puts at risk and what it changes for which roles, so a leadership team can choose on the trade-offs. It turns a leader's rough notes into an options paper an HRBP can put in front of them.

## When to use

- "The ops director wants options for pulling transport planning into one hub."
- "Give me two or three ways we could structure customer service after the merger."
- "We think there's a layer too many in the warehouse. What are the options?"
- "Turn these notes from the MD into structure options with pros and cons."
- "I need an options paper for leadership on Tuesday, and they want to see the trade-offs."

This skill drafts only: it builds options from a brief or a leader's notes. Wrong tool for costing the chosen option and planning the legal steps (use Restructure Business Case), or for deciding who fills the new roles, which is a separate, fair process run by people.

## Inputs

Ask once for anything missing. Defaults in brackets.

1. **Essential:** the problem the structure has to solve and the goal it serves, in a sentence or two (e.g. "planning is duplicated across three depots and late loads are rising").
2. **Essential:** today's structure as roles: teams, headcount by site, reporting lines. [an org chart export with names removed is fine]
3. The leader's design criteria or must-haves. [none given; Claude proposes four to six for the leader to confirm]
4. Constraints: budget, sites and space, the hours the work must be covered, systems changes, recognised unions, dates. [no extra budget; current sites; current hours]
5. How many options, and any the leader has ruled out. [three, one of them the least change that fixes the problem]

Never ask for names, performance ratings, ages, health, family situations or anything else about individuals. A structure is designed around the work and the roles. Who fills them is decided later, by people, through a fair process.

## Steps

1. Read what the user has given, including attachments and any leader's notes or emails. This skill drafts only: if the user wants an existing options paper checked, say so, then offer to redraft it as options from the same brief. If the input is rough notes, first list every problem in it against the Quality checks (a missing essential, a name where a role belongs, an option already decided, an assumption about a group of people, figures that don't add up), with where it is and why it matters.
2. Ask for missing essentials in one message, five questions at most, showing the defaults. If the user says "just draft it", use the defaults and list them as assumptions.
3. Map the work before drawing any boxes. List the main activities, where and when they happen (sites, shifts, hours of cover), volumes if given, and who the team serves inside and outside the organisation. Every option has to fit this work.
4. Set four to six design criteria in priority order, drawn from the problem and the leader's goals. Write each so an option can be judged against it, e.g. "planning cover 24 hours a day with no single point of failure". Replace vague words like "agile" or "joined-up" with what they would look like in this team. Mark any criterion you proposed yourself as proposed.
5. Build the options, each with a different organising logic: by site, by activity, by customer, by end-to-end process, or a hub with some local roles. Option A is always the least change that fixes the problem, so leaders compare the bigger moves against something real. Three versions of one chart count as one option.
6. For each option, write:
   - the organising logic in one line;
   - the roles, numbers, sites and reporting lines, with a headcount total;
   - spans of control (direct reports per manager) and layers (levels from the front line to the leader), noting any manager with only one or two reports or an unusually wide span, and whether the work suits it;
   - what changes for each group of roles;
   - one-off and running costs, as figures from the user or placeholders;
   - two to four risks, and what must be true for the option to work.
7. Test each option against the rest of Galbraith's Star Model (strategy, processes, rewards and people). Write down the knock-ons: handoffs and systems that must change, pay, grades or allowances that would have to move, skills and training needed. These become costs and consultation points later.
8. Compare the options in one table, scoring each against each criterion as meets, partly or does not, with a one-line reason. Then write the main trade-off of each option in one plain sentence ("cheapest to run, but a power cut at one building stops planning for every site").
9. Flag the people and legal points for each option without deciding anything about anyone: roles that change, move site or could be at risk; any change to pay, hours or other terms; whether 20 or more people at one site could face dismissal within 90 days, which brings collective consultation; that from January 2027 dismissing someone for refusing a change to pay, hours or similar terms is automatically unfair in most cases; any recognised union. Point to the Restructure Business Case and Consultation Plan skills.
10. Leave the choice with the leadership team. Give a recommendation only if the user asks, labelled as a draft view, naming the criterion that decides it.
11. Run the Quality checks and fix what fails.
12. Present the options paper, then **Assumptions** and **Check before you use it** (headcount by site, the hours the work needs, space at each site, costs, mobility clauses in contracts, which grades the union covers).
13. Offer a .docx, a one-slide version of the comparison table, or the Restructure Business Case skill for the option leadership chooses.

## Output format

**Org design options: [team or function]**
Prepared by [role] for [audience], [date]. Status: options for discussion.

1. **The brief**: problem, goal, scope (in and out) and constraints, in five lines or fewer.
2. **Design criteria**, numbered in priority order, with proposed ones marked.
3. **Today's structure**
   | Team | Role | Headcount by site | Reports to |
   Then spans and layers in one line, and the headcount total.
4. **Option A: [short name]**, then Options B and C in the same shape:
   - Organising logic: [one line]
   - Structure: | Role | Number | Site | Reports to |
   - Headcount: [today] to [proposed], with the change by role and site
   - Spans and layers: [one line]
   - What changes, by role group: [bullets]
   - Knock-ons for processes, rewards and people: [bullets]
   - Cost: one-off [£ or placeholder]; running [£ change a year or placeholder]
   - Risks: [two to four]
   - Must be true for it to work: [one to three]
5. **Comparison**
   | Criterion | Option A | Option B | Option C |
   Each cell: meets, partly or does not, plus a reason.
6. **The trade-offs**: one sentence per option.
7. **People and legal flags**: per option, as in step 9.
8. **Decisions for [leadership team]**: the choice of option, and any criteria still to confirm.

Three pages at most for three options.

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `create_note` and `update_note`. Tool names may carry a
prefix. If there is no such connector, skip this section silently and work
exactly as the rest of this skill says.

**When:** once the options paper has been presented with the Assumptions and
Check before you use it lists (step 12), and after the follow-up offer in
step 13. Skip it for the Try it example.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the org design options paper. If there is one,
   offer to update it (`update_note`) instead of making a second one.
2. **Ask once, before the first write,** in two or three lines: that you can
   save the org design options paper as a note, its title, the space
   (`list_spaces`; suggest one, let the user pick), and who will be able to
   see it. A new note is private to the user unless the tool is told
   otherwise: say so. If the user already answered the AgentTask question
   for this job earlier in this session, use that answer and don't ask
   again. If they say no, go on without AgentTask and don't ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the org design options paper as delivered, and the
   open questions or next steps; write "None" if there are none.
4. **Say what was saved,** with its link.

Never put secrets, keys or private customer data in a note, task or comment.
This skill's results can hold personal, legal or financial details. Keep the
note private, and say so in your question. This step changes nothing else in
this skill: it comes after the skill's own result and does not replace any
file or message the skill asks for. If a call to AgentTask fails, say so in
one line and carry on.

## Try it

`examples/larkspur-planning-hub-notes.md` is an email from the operations director at Larkspur Freight, a fictional 600-person logistics firm, asking for options to bring transport planning into one hub. When the user says "try it", "show me" or "use the example", read that file, list every problem you find in it, then draft the options with each problem fixed or left as a visible placeholder. The answers are in `sample-data/answer-key.md` in the pack's GitHub repo (github.com/JordzPope/claude-skills-hr-business-partners), outside this skill, so the user can check your work. Use the example's facts only for this; never carry them into a draft of the user's own case.

## Quality checks

- Every option is scored against every design criterion, with a one-line reason for each score.
- Each option has a different organising logic, and one is the least change that fixes the problem.
- Headcount adds up for today's structure and for every option, and the change is shown by role and site.
- Roles only: no names, no option built around a particular person, and nothing about any group's age, health, family situation or other protected characteristic shapes an option.
- Each option is written on its merits, and none is presented as already decided.
- Every option that moves or removes roles, or changes terms, carries the consultation and January 2027 flags.
- Every cost, headcount and date comes from the user or is a visible placeholder.

## Guardrails

- The one rule for this pack: "Claude drafts and checks the paperwork. A person hears the employee out and makes every decision about them." Here the leadership team chooses the structure, and who goes into which role is decided later by people, through a fair process that hears each employee out.
- Personal data: work with roles and headcounts. Strip names from any org chart before it goes into the chat, and follow your organisation's AI policy. If the user includes names or personal details, work with roles instead and say you've done so.
- Fairness: design around the work. Never infer or mention anyone's protected characteristics, and never assume how a group will react to a change because of their age, health or family situation; the people themselves answer that in consultation. Hold every option to the same criteria.
- Law: a structure that removes, moves or changes roles brings consultation duties under UK law. Check Acas guidance on redundancy and consultation and the current position on GOV.UK, including the Employment Rights Act 2025 changes due in January 2027. This is a draft for discussion, never legal advice.
- No invented facts: headcounts, costs, volumes and dates come from the user or stay as placeholders.
