---
name: handbook-policy-review
description: Checks an employee handbook or a set of HR policies against current UK employment law, US federal law and the law of each state where staff work, and against what actually happens at work, then lists missing policies, outdated wording, unlawful or risky rules and contradictions in priority order with proposed wording. With no handbook, it drafts the list of policies an employer needs and what each must cover. Use when an HR manager, HR adviser, people operations lead or HR compliance specialist asks for a handbook review, a policy audit, a staff handbook health check, an employee handbook update for new laws, a check of policies against the Employment Rights Act 2025, a multistate handbook review, which HR policies are legally required, or whether a policy still matches what managers do.
---

> Modified by AgentTask on 2026-12-31: an optional AgentTask step was added. See AGENTTASK-CHANGES.md.

# Handbook Policy Review

Produces a review of a staff handbook or a set of policies: which policies the law requires for your sites and headcount and whether you have them, what's out of date, which rules are unlawful or risky, where policies contradict each other and where practice has drifted from the page, in priority order with proposed wording. With no handbook, it drafts the list of policies you need. It turns the yearly handbook review into one sitting and a short list of fixes.

**Data rule, before anything else:** never put real employees' names or identifying data into the chat: no names, employee or payroll numbers, National Insurance or Social Security numbers, passport, visa or share code details, tax references, dates of birth, home addresses, contact or bank details, and no health information. Replace people with made-up labels (A, B, C) and work from roles, counts, dates and document titles. If any of this appears in what the user shares, don't repeat it or work from it: say so plainly, ask them to remove it (start a new chat if their tool can't delete it), and carry on with labels.

## When to use

- "Can you check our staff handbook against the Employment Rights Act changes?"
- "We've got people in California, New York and Texas now. Is our US handbook still OK?"
- "Which policies are we legally required to have?"
- "Review our sickness and harassment policies before the board signs them off."
- "Our handbook says one thing and the shift managers do another. Help me find the gaps."

Wrong tool for telling staff about a change once it's agreed (use Policy Change Notice), for the staff privacy notice itself (use Employee Privacy Notice) or for who needs which training (use Mandatory Training Matrix). Individual cases go through your own procedures, where a person decides.

## Inputs

Ask once for anything missing. Defaults in brackets.

1. **Essential: where your staff work:** UK (England, Scotland and Wales; say if Northern Ireland), US (federal plus the states where you have employees), or both. [no default; ask]
2. **Essential:** the handbook or policies, attached or pasted, or a list of policy titles if that's all you have. [no handbook: draft the list of policies you need]
3. Headcount in each country, and in each US state, counting remote staff in the state they work from. [UK 250 or more, US 50 or more, so every threshold applies; findings that depend on headcount are flagged]
4. What actually happens on the policies that drift most: hours and overtime, sickness reporting and pay, holiday booking and carry-over, how harassment concerns are raised and handled, and monitoring of devices, vehicles or CCTV. [not confirmed; each possible gap is listed as a question to check]
5. Which policies are contractual, and any recognised union or collective agreement. [non-contractual unless the policy says so; no union]
6. When the handbook was last reviewed. [the date on the document; if there's none, assume before April 2026]

Never ask for names, case details, anyone's health, immigration status or protected characteristics. A handbook review doesn't need them. If pasted extracts include a named person or a real case, work with the role and say you've done so.

## Steps

Numbers in square brackets in these steps and the Quality checks are defaults. Use the user's own figure if they give one; otherwise use the default without asking.

1. Read what the user has given, including attachments. If they've given a handbook, policies or an earlier review, this is a check job: run the Quality checks on it, list every problem with where it sits (policy and section) and why it matters, then write the corrected wording. If they've given only titles or nothing, this is a draft job: build the list of policies they need (step 4) and mark what they have.
2. Ask for missing essentials in one message, five questions at most, showing the defaults. Spend spare questions on what actually happens in the policies that carry most risk for their sites. If they say "just draft it", use the defaults and list the assumptions, but still ask where staff work, because it has no default.
3. Read `rules/uk.md` for UK staff, `rules/us.md` for US staff, or both if staff work in both countries, and then produce separate UK and US sections. Write each section in that country's spelling and terms (UK: organisation, holiday, National Insurance number; US: organization, PTO or vacation, Social Security number). For US staff, apply federal rules by headcount first, then the rules of each state where staff work. If a state, or Northern Ireland, isn't covered in the rules file, say so and name where to check.
4. Map coverage. List every policy the rules file marks as required by law, then the ones it says the law expects you to explain, for the user's countries, states and headcount. Mark each present, partly or missing, and say which law or threshold puts it on the list.
5. Review each policy present, in this order:
   - **Accuracy:** every figure, eligibility rule, time limit and date against the rules file. Flag wording written before a law changed: in the UK, sick pay, family leave and harassment wording from before April and October 2026, and anything that relies on two years' service for unfair dismissal; in the US, state leave, pay and break rules for each state where staff work.
   - **Unlawful or risky rules:** anything that limits a right the law protects, such as the right to be accompanied, to discuss pay, to take protected leave, to raise a concern or, in the US, to act together about pay and working conditions under the NLRA.
   - **Contradictions:** two policies, or a policy and the contract, giving different answers on the same point. Say which should win.
   - **Practice:** compare each answer from step 2 with its policy. Where they differ, the gap is a finding even when the policy itself is lawful, because what happens is what a tribunal, court or inspector looks at.
   - **Status:** does the policy say whether it's contractual? A US handbook needs an at-will statement and a line saying the handbook isn't a contract.
6. Give each finding a priority. Priority 1: unlawful now, or creating liability now (pay owed, a right denied); fix within [30] days. Priority 2: out of date or missing, or made wrong by a law change dated in the next [six] months; fix before that date. Priority 3: unclear or risky wording, or good practice; fix at the next review.
7. For each finding, give the policy and section, the problem in one sentence, the rule and its source, the fix and a proposed owner by role. Where the fix changes a contractual term, say so and point to the agreement or consultation steps in the Policy Change Notice skill.
8. Write proposed wording for every priority 1 and 2 finding, marked "proposed wording", in plain English, with placeholders for the organisation's own figures (company sick pay, notice periods, holiday allowance).
9. Run the Quality checks and fix what fails.
10. Present the review, then **Assumptions** and **Check before you use it**: each finding against the live source, headcount by state, the practice answers with the managers involved, and which policies are contractual.
11. Offer a .docx, the Policy Change Notice skill to tell staff about the changes, the Mandatory Training Matrix for any training a policy promises, or the Employee Privacy Notice where monitoring or data wording was flagged.

## Output format

**Handbook policy review: [organisation]** · [countries and states] · Checked against rules current to November 2026 · Prepared by [role], [date]

One part per country when staff work in both, UK first, each in its own spelling.

1. **Summary:** [n] findings: [n] priority 1, [n] priority 2, [n] priority 3. The three most urgent, one line each. Under 120 words.
2. **Priority list**
   | # | Priority | Policy and section | Problem | Rule and source | Fix | Owner (proposed) | Fix by |
3. **Policies you need**
   | Policy | Why (law or threshold) | Status: present, partly, missing | Note |
4. **Practice gaps**
   | Policy | What it says | What happens | Risk | Fix |
5. **Contradictions**
   | Policy A says | Policy B (or the contract) says | Which should win |
6. **Proposed wording:** one subsection per priority 1 and 2 finding, headed with its number from the priority list.
7. **Assumptions** and **Check before you use it**

Tables carry the detail; keep prose to the summary and the proposed wording.

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `list_task_groups`, `create_note`, `create_task`,
`create_subtask` and `link_entities`. Tool names may carry a prefix. If
there is no such connector, skip this section silently and work exactly as
the rest of this skill says.

**When:** after step 11, once the review, its assumptions and the "Check
before you use it" list have been shown and the user has answered the offer
of other formats. If there are no priority 1 or 2 findings, offer the note
only. Skip it for a run on the fictional Quellbrook example.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the handbook policy review and for a task about
   the same work. If either exists, show it and offer to update or reuse it.
2. **Ask once, for both, before the first write,** in two or three lines:
   that you can save the handbook policy review as a note and create one
   task with one subtask for each of the priority 1 and 2 findings, linked
   to the note; the space and group (`list_spaces`, `list_task_groups`;
   suggest one, let the user pick); and who will be able to see the note. A
   new note is private to the user unless the tool is told otherwise: say
   so, and offer to share it with the space if teammates should read it. The
   user may take one part and drop the other. If they already answered the
   AgentTask question for this job earlier in this session, use that answer
   and don't ask again. If they say no, go on without AgentTask and don't
   ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the handbook policy review as delivered, and the open
   questions or next steps; write "None" if there are none.
4. **Create the task** (`create_task`, then `create_subtask` for each of the
   priority 1 and 2 findings, in the order and with the titles used in the
   handbook policy review), with one sentence on the goal in its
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

`examples/quellbrook-uk-handbook-extract.md` and `examples/quellbrook-us-handbook-extract.md` are handbook extracts, with notes on what actually happens, from Quellbrook Foods, a fictional 700-person food maker with a factory and head office in Leicester, a distribution centre in Columbus, Ohio, a Chicago office and remote sales staff in five US states. Each has problems planted in it. When the user says "try it", "show me" or "use the example", ask whether they want the UK or the US example unless they've already said, then read that file, run the check job on it and list every problem you find before writing the corrected version. The answers are in `sample-data/answer-key.md` in the pack's GitHub repo (https://github.com/JordzPope/claude-skills-hr-compliance), outside this skill, so the user can check your work. Use the example's facts only for this; never carry them into a draft of the user's own case.

## Quality checks

- Every policy the rules file lists as required for the user's countries, states and headcount appears under Policies you need as present, partly or missing.
- No figure, eligibility rule, time limit or date in the handbook conflicts with the rules file for its country, and wording written before a law changed is flagged with the date it changed.
- No rule limits a right the law protects (to be accompanied, to discuss pay, to take protected leave, to raise a concern, or to act together about working conditions), and every rule applies the same way to everyone it covers.
- Every answer the user gave about what actually happens is compared with its policy, and every mismatch appears under Practice gaps.
- Where two policies, or a policy and the contract, give different answers on the same point, there's a finding that says which should win.
- Every finding names the rule and its source and has a priority, a fix and a proposed owner by role; wording, owners and dates Claude supplied are marked proposed and listed under Check before you use it.

## Guardrails

- The one rule for this pack: Claude drafts and checks the paperwork against the rules. A person confirms the law and makes every call about an employee. This review flags what looks out of date or risky. A person checks each finding against the live source and decides what changes, and nothing in it is a decision about anyone's case.
- Personal data: a handbook review needs none. Work with roles and follow your organisation's AI policy. UK GDPR and the Data Protection Act 2018 cover UK staff data; for US staff, state privacy laws apply, such as the CCPA for California employees. Never paste passports, visas, National Insurance or Social Security numbers, medical information or bank details.
- Fairness: every rule should apply the same way to everyone it covers, and any discretion needs written criteria. Flag rules that could fall harder on one group, such as dress codes, language requirements or absence triggers that count disability or pregnancy absence, under the Equality Act 2010 in the UK and Title VII and the ADA in the US. Never infer or mention anyone's protected characteristics.
- Law: UK sources are legislation.gov.uk, GOV.UK, the Acas Code of Practice on disciplinary and grievance procedures, the EHRC, the ICO and the HSE; Northern Ireland has its own law (nidirect, the Labour Relations Agency). US sources are the DOL, the EEOC, the NLRB, OSHA and the department of labor and civil rights agency of each state. Check the current version of each. This is a draft and never legal advice; take advice from employment counsel on anything contentious, on any rule you plan to keep after it's flagged, and before changing contractual terms.
- No invented facts: the organisation's figures, practices and dates come from the user or stay as placeholders. Never assume what managers do; ask, or mark it unconfirmed.
