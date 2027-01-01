---
name: change-impact-assessment
description: Drafts or checks a change impact assessment for a UK restructure, relocation, merger of teams, new system or new shift pattern, showing every affected group by role, site and shift, how hard the change hits each one, what each group needs to hear, from whom and when, and which groups need formal consultation. Use when an HR business partner or change lead asks for a change impact assessment, an impact analysis, a stakeholder impact map, who is affected by a change, a people impact summary for a restructure paper, or a check of an impact assessment before it goes to the leadership team.
---

> Modified by AgentTask on 2026-12-31: an optional AgentTask step was added. See AGENTTASK-CHANGES.md.

# Change Impact Assessment

Produces the assessment an HR business partner takes to a leadership team before a change is announced: every group the change touches, how far it touches them, what each group needs to hear and who should say it, and which groups need formal consultation. Or checks one someone has already written. It turns a change plan into a people plan before anyone briefs a manager.

## When to use

- "We're merging three planning teams into one hub. Who's affected and how badly?"
- "Do a change impact assessment for the new warehouse system going live in spring."
- "I need a stakeholder impact map for the restructure paper."
- "Check this impact assessment before it goes to the ops board."
- "What does each team need to hear when we announce the new shift pattern?"

Wrong tool for the consultation timetable (use Consultation Plan), the case for the change (use Restructure Business Case) or the words managers will say (use Manager Briefing Pack).

## Inputs

Ask once for anything missing. Defaults in brackets.

1. **Essential:** the change in a few sentences: what moves, stops or starts, where, and when it's meant to go live.
2. **Essential:** the teams in scope, by role, site and shift, with headcounts. [taken from an attached org chart or headcount export]
3. What's decided and what's still a proposal. [everything is a proposal until consultation ends]
4. Known changes to terms: pay, hours, shift pattern, place of work, reporting line. [none known; each marked "unknown"]
5. Who will announce it, and the planned date. [the business area director; date as a placeholder]

Never ask for names, health details, protected characteristics or anyone's personal circumstances. Group people by role, site and shift. If the user names individuals, replace them with roles and say so.

## Steps

1. Read what the user has given, including any attachment. If they've given an existing assessment, this is a check job: run the Quality checks on it, list every problem with where it sits and why it matters, then write a corrected assessment.
2. Ask for missing essentials in one message, five questions at most, with the defaults shown. If they say "just draft it", use the defaults and list them as assumptions.
3. List the groups. Start with the people whose own work changes, then the people around them: who hands work to the team, who takes work from it, who manages it, and who runs the systems, pay and rotas it depends on. Read the change description line by line; every group it mentions gets a row. Split a group wherever the impact differs, for example the same role at two sites, or day and night shifts.
4. Give each group a headcount and add them up. The total of directly affected groups must match the headcount in scope. Show the sum under the table.
5. Rate each group on seven areas: tasks, place of work, hours or shift, pay and terms, reporting line, skills and systems, job security. Then give an overall level:
   - **High:** any change to place of work, pay, hours, shift pattern or other terms; any role at risk; or a new role people must apply for.
   - **Medium:** a new manager, a new process or system that needs training, or a big change to daily tasks with terms unchanged.
   - **Low:** works alongside the change and needs to know about it.
   One High area makes the whole group High. Never average the areas down, and apply the same definitions to every group.
6. Flag the formal steps. Any group with a role at risk or a change to terms needs consultation. Count the proposed dismissals at each establishment (usually the site people are assigned to) within 90 days: 20 or more means collective consultation (Consultation Plan); a change to terms by agreement points to Contract Change Proposal. Mark each flag "to confirm with HR or legal".
7. Find each group's first ADKAR gap. ADKAR names five things people need to change: Awareness of why, Desire to take part, Knowledge of how, Ability to do it, Reinforcement to keep it going. The first gap is the first one the group won't have on announcement day. Most groups start at Awareness; a group that has heard rumours may already have awareness and lack desire.
8. For each group write two to four key messages that close that first gap, in plain English, with the messenger (usually a leader announces and the group's own line manager follows up the same day), the timing relative to the announcement, the channel and the support needed. Groups losing something (a site, a team, a shift) hear what's ending before what's new, as Bridges' transition model describes: people let go of the old before they take up the new.
9. Check every message against what's decided. Where the outcome depends on consultation, say that, and give the date it'll be known or a placeholder.
10. Add one risk per High group: what could go wrong for the people or the operation (people leaving before go-live, a gap in cover, rumours on the shift) and the mitigation, with an owner role.
11. List the open decisions: what isn't decided, who decides, by when.
12. Run the Quality checks and fix what fails.
13. Present the assessment, then **Assumptions** and **Check before you use it** (headcounts against the latest payroll report, whether a recognised union covers any group, which decisions are truly made, any mobility clauses in the contracts).
14. Offer a .docx, a one-slide summary for the leadership team, or the Consultation Plan or Manager Briefing Pack skill next.

## Output format

**Change impact assessment: [change name]**
Prepared by [role], [date]. Status: draft for [meeting and date].

1. **The change**: three to five sentences: what, where, when, and what's decided versus proposed.
2. **Groups affected**
   | Group (role, site, shift) | Headcount | Direct or indirect | Tasks | Place | Hours or shift | Pay and terms | Reporting line | Skills and systems | Job security | Overall |
   Each area cell holds H, M, L or "none". Under the table: "Directly affected: [a + b + c = total]".
3. **Formal steps flagged**
   | Group | Why | Route (collective consultation, individual consultation, change by agreement) | To confirm with |
4. **What each group needs to hear**
   | Group | First ADKAR gap | Key messages | Messenger | Timing | Channel | Support |
5. **Risks and mitigations**
   | High group | Risk | Mitigation | Owner |
6. **Open decisions**
   | Decision | Who decides | By when |

Two pages at most. Tables first; prose only where a judgement needs explaining.

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `list_task_groups`, `create_note`, `create_task`,
`create_subtask` and `link_entities`. Tool names may carry a prefix. If
there is no such connector, skip this section silently and work exactly as
the rest of this skill says.

**When:** once the assessment (or the corrected version, in a check job) has
been presented with the Assumptions and Check before you use it lists (step
13), and after the follow-up offer in step 14. Skip it for the Try it
example.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the change impact assessment and for a task
   about the same work. If either exists, show it and offer to update or
   reuse it.
2. **Ask once, for both, before the first write,** in two or three lines:
   that you can save the change impact assessment as a note and create one
   task with one subtask for each of the risk mitigations and open
   decisions, linked to the note; the space and group (`list_spaces`,
   `list_task_groups`; suggest one, let the user pick); and who will be able
   to see the note. A new note is private to the user unless the tool is
   told otherwise: say so. The user may take one part and drop the other. If
   they already answered the AgentTask question for this job earlier in this
   session, use that answer and don't ask again. If they say no, go on
   without AgentTask and don't ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the change impact assessment as delivered, and the
   open questions or next steps; write "None" if there are none.
4. **Create the task** (`create_task`, then `create_subtask` for each of the
   risk mitigations and open decisions, in the order and with the titles
   used in the change impact assessment), with one sentence on the goal in
   its description, and link the note to it (`link_entities`). When reusing
   a task, add only the subtasks it lacks. If the note is private and the
   task is not, say so: teammates who open the task cannot read the note.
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

`examples/larkspur-hub-impact-assessment.md` is a draft assessment from Larkspur Freight, a fictional 600-person logistics firm, for merging transport planning into one hub, with problems planted in it. When the user says "try it", "show me" or "use the example", read that file, run the check job on it and list every problem you find before rewriting the assessment. The answers are in `sample-data/answer-key.md` in the pack's GitHub repo (github.com/JordzPope/claude-skills-hr-business-partners), outside this skill, so the user can check your work. Use the example's facts only for this; never carry them into a draft of the user's own case.

## Quality checks

- Every group is defined by role, site and shift with a headcount, and the directly affected headcounts add up to the total stated.
- Every group facing a change to place of work, pay, hours, shift pattern or job security is rated High.
- Every group the change description mentions, including people who work with the changed team, has a row in the groups table.
- Every High group has a formal step flagged and a risk with a mitigation and an owner.
- Every group has a first ADKAR gap, key messages, a messenger and a timing.
- No message promises an outcome that depends on consultation, such as "no one will lose their job" or "your role continues".
- No names, health details or protected characteristics appear anywhere.

## Guardrails

- The one rule for this pack: Claude drafts and checks the paperwork. A person hears the employee out and makes every decision about them. This assessment maps groups. Who stays, moves or leaves is decided by people after consultation, and each person's own circumstances are heard in a one-to-one.
- Personal data: roles, sites, shifts and headcounts only. Follow your organisation's AI policy before pasting in an org chart, and strip names first.
- Fairness: apply the same impact definitions to every group. Never infer or mention protected characteristics. If the change may fall harder on one group (a night shift, part-time staff), say so in neutral terms and recommend HR runs an equality impact assessment on its own data, outside this chat.
- Law: consultation duties come from the Trade Union and Labour Relations (Consolidation) Act 1992, with changes from the Employment Rights Act 2025 due in 2027. Check the current position on GOV.UK and in Acas guidance on redundancy and on changing employment contracts. This is a draft, never legal advice.
- No invented facts: headcounts, dates and decisions come from the user or stay as placeholders.
