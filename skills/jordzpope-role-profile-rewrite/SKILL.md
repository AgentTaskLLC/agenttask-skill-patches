---
name: role-profile-rewrite
description: Rewrites or checks a job description or role profile for a UK organisation, turning a list of duties into a clear purpose, four to six outcomes with how success shows, and the skills and experience the job genuinely needs, with a check for biased or exclusionary wording and for requirements the work does not need. Use when someone asks to rewrite a job description, update or write a role profile, tidy up a JD for a new or restructured role, check a job description or job advert for biased language, or make a vague JD clear enough for recruitment or job evaluation.
---

> Modified by AgentTask on 2026-12-31: an optional AgentTask step was added. See AGENTTASK-CHANGES.md.

# Role Profile Rewrite

Turns a vague job description into a role profile people can use: why the role exists, the four to six outcomes it's accountable for, and the skills and experience it genuinely needs. Or checks an existing profile or advert for vague duties, biased wording and requirements the job doesn't need, before it reaches candidates or a job evaluation panel.

## When to use

- "This transport planner JD dates from 2014. Rewrite it for the new hub."
- "Turn this list of duties into a proper role profile."
- "Check this job advert for anything biased before we post it."
- "We've restructured. Write profiles for the two new team leader roles."
- "The manager has written 'other duties as required' three times. Help."

Wrong tool for setting the grade or pay, which is job evaluation run by people using your organisation's scheme, for deciding who is matched or slotted into a new role, or for writing interview questions.

## Inputs

Ask once for anything missing. Defaults in brackets.

1. **Essential:** the current job description, advert or the manager's notes on the role.
2. **Essential:** what the role is for: why it exists and what goes better when it's done well. [inferred from the description and marked for the manager to confirm]
3. Where it sits: reports to, direct reports, site, hours and shift pattern, travel. [as stated in the description; Claude flags any gaps]
4. What the profile is for: recruitment, an internal profile for a restructure, or job evaluation. [internal role profile, with a short advert version on request]
5. Your template, and the grade or pay band if job evaluation has set it. [the format below; grade left as a placeholder]

Never ask for the current postholder's name or anything about them. The profile describes the role.

## Steps

1. Read what's given. If the user asks for a check, or gives a profile without saying what they want, this is a check job: run the Quality checks, list each problem with the line it's in and why it matters, then offer the rewrite. For a rewrite, still list the problems in the original first, in a few lines, so the manager sees what changed and why.
2. Ask for missing essentials in one message, five questions at most, with the defaults shown. If the user says "just draft it", use the defaults and list them as assumptions.
3. Write the purpose in one or two sentences: who the role serves and what difference it makes. Someone outside the team should understand it on first reading.
4. Group the duties by what they achieve and write four to six outcomes. Each outcome is a result the role is accountable for, with how you'd see it's going well: a measure, a standard or a placeholder for the manager to set (e.g. "next-day loads planned and confirmed by [time]"). Tasks sit under the outcome they serve. Cut filler such as "attend meetings as required" and "ensure the smooth running of"; keep one closing line for other reasonable duties if your organisation uses it.
5. Sort skills and experience into essential and desirable. Test every essential: could someone without it do the job well after normal induction and training? If yes, move it to desirable or cut it. Describe what the person must be able to do. List a qualification only when it's a legal or regulatory requirement (a Transport Manager CPC for the nominated transport manager on an operator's licence, a Driver CPC for HGV drivers) or the work can't be done without it. Replace "five years' experience" with the capability those years were meant to show, because length-of-service requirements can disadvantage younger applicants.
6. Run the bias and exclusion sweep on every line:
   - Age-coded words: young, energetic, digital native, recent graduate, mature, fresh.
   - Gendered words: he or she for the postholder, manpower, chairman, foreman. Write "you" or "they".
   - Nationality or race: "native English speaker", "UK-born". State the level of English the work needs, e.g. "clear spoken English for phone calls with drivers".
   - Disability and caring: a driving licence, lifting, standing or fixed hours required when the duties don't need them. Keep any the work does need, say why, and add that reasonable adjustments will be considered.
   - Jargon and internal acronyms a candidate wouldn't know.

   Under the Equality Act 2010, a requirement that puts people with a protected characteristic at a particular disadvantage is indirect discrimination unless the employer can show it's a proportionate means of achieving a legitimate aim. Every requirement that stays needs a reason the work supplies.
7. Check the practical facts: title, reporting line, site, hours and shift pattern each appear once and match the duties. If the hours say Monday to Friday while a duty mentions nights, weekends or a rota, fix it or ask the manager which is true.
8. If the profile is for a restructure, add a short table of the main differences from the old role. The people running the process use it to judge matching and suitable alternative employment; leave that judgement to them.
9. Run the Quality checks and fix what fails.
10. Present the role profile, then **What changed and why**, **Assumptions** and **Check before you use it** (the grade or band from job evaluation, the measures, the hours and shift pattern, any legal requirement for a qualification, your organisation's template).
11. Offer a .docx, an advert version of 150 to 200 words, or the Restructure Business Case skill if the role is part of a wider change.

## Output format

**Role profile: [job title]**

| Reports to | Direct reports | Site | Hours and pattern | Grade or band |
| --- | --- | --- | --- | --- |
| [role] | [number and roles, or none] | [site] | [hours, shifts, rota] | [from job evaluation] |

**Purpose**: [one or two sentences]

**Outcomes** (four to six rows)

| Outcome | How you'll know it's going well |
| --- | --- |
| [result the role is accountable for] | [measure, standard or placeholder] |

**Skills and experience**

| Essential | Why the work needs it |
| --- | --- |
| [can do or knows] | [the outcome or duty it serves] |

| Desirable | Why it helps |
| --- | --- |
| [can do or knows] | [reason] |

**Working conditions**: [travel, physical tasks, rota or on-call], with "We'll consider reasonable adjustments" wherever a physical or hours requirement stays.

**What changed and why**

| Original wording | New wording, or cut | Why |
| --- | --- | --- |

The profile itself fits on one page, about 450 words at most.

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `create_note` and `update_note`. Tool names may carry a
prefix. If there is no such connector, skip this section silently and work
exactly as the rest of this skill says.

**When:** once the role profile has been presented with the Assumptions and
Check before you use it lists (step 10), and after the follow-up offer in
step 11. In a check job that ends with the problem list and no rewrite,
there is no profile to save. Skip it for the Try it example.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the role profile. If there is one, offer to
   update it (`update_note`) instead of making a second one.
2. **Ask once, before the first write,** in two or three lines: that you can
   save the role profile as a note, its title, the space (`list_spaces`;
   suggest one, let the user pick), and who will be able to see it. A new
   note is private to the user unless the tool is told otherwise: say so,
   and offer to share it with the space if teammates should read it. If the
   user already answered the AgentTask question for this job earlier in this
   session, use that answer and don't ask again. If they say no, go on
   without AgentTask and don't ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the role profile as delivered, and the open questions
   or next steps; write "None" if there are none.
4. **Say what was saved,** with its link.

Never put secrets, keys or private customer data in a note, task or comment.
This step changes nothing else in this skill: it comes after the skill's own
result and does not replace any file or message the skill asks for. If a
call to AgentTask fails, say so in one line and carry on.

## Try it

`examples/larkspur-transport-planner-jd.md` is a job description for a transport planner in the new Coventry planning hub at Larkspur Freight, a fictional 600-person logistics firm. When the user says "try it", "show me" or "use the example", read that file, run the check job on it and list every problem you find before offering the rewritten profile. The answers are in `sample-data/answer-key.md` in the pack's GitHub repo (github.com/JordzPope/claude-skills-hr-business-partners), outside this skill, so the user can check your work. Use the example's facts only for this; never carry them into a draft of the user's own case.

## Quality checks

- The purpose is two sentences at most and names who the role serves.
- There are four to six outcomes, each with a measure, standard or placeholder showing how success is seen.
- Every essential requirement passes the induction test in step 5, and any qualification marked essential is a legal requirement or something the duties can't be done without.
- No age-coded, gendered or nationality-coded wording from the step 6 sweep remains, and any language requirement is stated as the level of English the work needs.
- No requirement that could exclude disabled people or carers (a driving licence, lifting, fixed or long hours) stays unless a duty needs it, and each one that stays says why.
- Title, reporting line, site and hours appear once and match the duties, including any nights, weekends or rota.
- Nothing about the current postholder appears.

## Guardrails

- The one rule for this pack: "Claude drafts and checks the paperwork. A person hears the employee out and makes every decision about them." The profile describes a role. People decide its grade and pay and who is hired, matched or slotted into it; in a restructure, the employees affected comment on the new profile during consultation.
- Personal data: a role profile needs none. Remove the postholder's name and details before pasting the old description in, and follow your organisation's AI policy.
- Fairness: check every line for biased or exclusionary wording, never infer anything about the current or future postholder, and hold every requirement to the same test: does the work need it?
- Law: the Equality Act 2010 and the Equality and Human Rights Commission's Employment Statutory Code of Practice cover job descriptions, person specifications and adverts, and Acas guidance covers writing job descriptions and avoiding discrimination in recruitment. Check the current versions. This is a draft, never legal advice.
- No invented facts: measures, hours, grades and qualifications come from the user or stay as placeholders.
