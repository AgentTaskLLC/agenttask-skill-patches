---
name: offer-and-contract-check
description: Checks an offer letter, contract of employment, written statement or job posting against the law, or drafts a compliant offer, listing every term the law requires that's missing and every term it rules out or makes risky, with suggested wording. UK: the written statement of particulars from day one, National Living Wage, holiday, Statutory Sick Pay from day one, deductions and protective equipment, notice and restrictive covenants. US: at-will wording, FLSA exempt salary floors and higher state floors, wage notices such as New York's, pay transparency and salary history rules, pay secrecy clauses and state non-compete rules. Use when an HR manager, HR adviser, recruiter or people operations lead asks to check an offer letter, review an employment contract or written statement of particulars, update an offer template after a law change, make an offer work for a new state, check a non-compete, or check a job posting for a pay range.
---

> Modified by AgentTask on 2026-12-31: an optional AgentTask step was added. See AGENTTASK-CHANGES.md.

# Offer and Contract Check

Checks an offer letter, contract, written statement or job posting for the terms the law requires and the ones it rules out, then writes a corrected version. Or drafts a compliant offer from the role details. It catches the clause that would cost money later while the document is still a draft.

**Data rule, before anything else:** never put real employees' names or identifying data into the chat: no names, employee or payroll numbers, National Insurance or Social Security numbers, passport, visa or share code details, tax references, dates of birth, home addresses, contact or bank details, and no health information. Replace people with made-up labels (A, B, C) and work from roles, counts, dates and document titles. If any of this appears in what the user shares, don't repeat it or work from it: say so plainly, ask them to remove it (start a new chat if their tool can't delete it), and carry on with labels.

## When to use

- "Can you check this offer letter before it goes out?"
- "We're hiring our first salesperson in Illinois. What has to change in our offer template?"
- "Does our factory contract still work after the April 2026 changes?"
- "Is this non-compete enforceable for someone working from home in California?"
- "Draft an offer letter for a night shift operative in Leicester."

Wrong tool for deciding whether someone is an employee or a contractor (use Worker Status Check first) or for reviewing a whole handbook (use Handbook Policy Review).

## Inputs

Ask once for anything missing. Defaults in brackets.

1. **Essential: where your staff work:** UK (England, Scotland and Wales; say if Northern Ireland), US (federal plus the states where you have employees), or both. For this skill, say where this person will work; in the US, the state and city, including a remote employee's home state. [no default; ask]
2. **Essential:** the documents to check, with names taken out: offer letter, contract or written statement, any restrictive covenant agreement, and the job posting if there is one. For a draft, the role details instead. [paste or attach]
3. The role: job title, site, hours or shift, full or part time, permanent or fixed term, pay and how it's paid; US: exempt or non-exempt. [as the document says; full time and permanent if it doesn't]
4. Headcount in the state or city where a rule depends on it (US pay transparency, paid sick leave). [ask only when a rule in the rules file turns on it]
5. UK pay band. [test against the National Living Wage for 21 and over, so nobody's age is needed]

Never ask for the candidate's name, age, date of birth, nationality, health or any other protected characteristic. If the user says a UK pay rate relies on a lower age band, ask only which band. If a pasted document names the candidate, use "the candidate" and say you've done so.

## Steps

1. Read what the user has given, including attachments. If they've given an offer, contract, statement or posting, this is a check job: run the Quality checks on it, list every problem with where it sits and why it matters, then write a corrected version. If they've given role details only, this is a draft job: draft the offer in the output format.
2. Ask for missing essentials in one message, five questions at most, showing the defaults. If they say "just draft it", use the defaults and list the assumptions.
3. Read `rules/uk.md` for a UK job and `rules/us.md` for a US job. If the user is checking jobs in both countries, read both and write a separate UK and US check. Write each in that country's spelling and terms (UK: organisation, holiday, written statement, National Insurance number; US: organization, PTO or vacation, offer letter, Social Security number). If today is more than six months after the date at the top of a rules file, say so at the top of the check. For Northern Ireland, say which points are in separate legislation there and point to nidirect.
4. List the terms the law requires for this job in this place, from the rules file, and mark each present, missing or wrong, with where it sits.
   - **UK:** every item of the principal written statement, due on or before the first day; the items allowed within two months; the right to work check before the start as a condition.
   - **US:** a clear at-will statement (every state but Montana); pay and how it's paid; the FLSA classification and why; the state wage notice at hire where the state requires one; the conditions (Form I-9, and any background check with its own written disclosure).
5. Test each term against the rules, in this order: pay against the minimum for the place (and, for a US exempt role, against the federal salary floor and any higher state floor); hours and overtime; holiday or PTO and sick pay; deductions and charges; notice and probation; restrictive covenants, against the law of the place where the person will work; confidentiality, pay secrecy, arbitration and non-disclosure terms; anything that takes away a statutory right.
6. For a job posting in a state or city with a pay transparency law, check the pay range and anything else the rule needs (Illinois: a general description of benefits).
7. Read the whole document for wording: one clause that contradicts another (an at-will statement and a guarantee), terms that differ for people in the same role, gendered or exclusionary words, and promises the user hasn't confirmed.
8. Sort each issue as **must fix** (a required term missing, or a term that's unlawful or void) or **should fix** (lawful but risky or unclear). For each, give the clause, the problem, the rule and its source, and either replacement wording or "take advice" where the fix needs a judgement (a restrictive covenant, an exempt classification).
9. Write the corrected version with every change in bold. For a draft job, fill the output format, with placeholders for anything you weren't given.
10. Run the Quality checks and fix what fails.
11. Present the check, then **Assumptions** and **Check before you use it**: the current minimum wage and exempt salary figures, state and city rules for the place of work, that the role's duties support any exemption, and that counsel has seen any restrictive covenant.
12. Offer a .docx, the UK principal written statement as a separate document, or the Onboarding Compliance Checklist skill for the new starter's first week.

## Output format

**Offer and contract check: [role], [site or state], [UK / US], checked [date]**

1. **Summary:** must fix [n], should fix [n]; the one or two that matter most.
2. **Required terms**

   | Term the law requires | Present? | Where | Fix |
   | --- | --- | --- | --- |

3. **Issues**

   | # | Clause | Problem | Rule (source) | Must or should | Suggested wording |
   | --- | --- | --- | --- | --- | --- |

4. **Corrected version:** the full document with every change in **bold**.
5. **Assumptions** and **Check before you use it.**

**Draft job:** the offer letter covers, in this order: role, start date and place of work; pay and how it's paid (US: exempt or non-exempt, and why); hours or shift; holiday or PTO and sick pay; benefits; probation and notice (UK) or the at-will statement (US); conditions (UK: right to work check before the first day, references; US: Form I-9, any background check); what comes next (UK: the written statement on or before day one; US: the state wage notice where required); how to accept, and by when. A UK draft adds the principal written statement as a second document.

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `create_note` and `update_note`. Tool names may carry a
prefix. If there is no such connector, skip this section silently and work
exactly as the rest of this skill says.

**When:** once the contract check or the drafted offer has been presented
with the Assumptions and Check before you use it lists (step 11), and after
the follow-up offer in step 12. Skip it for the Try it example.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the contract check or offer draft. If there is
   one, offer to update it (`update_note`) instead of making a second one.
2. **Ask once, before the first write,** in two or three lines: that you can
   save the contract check or offer draft as a note, its title, the space
   (`list_spaces`; suggest one, let the user pick), and who will be able to
   see it. A new note is private to the user unless the tool is told
   otherwise: say so. If the user already answered the AgentTask question
   for this job earlier in this session, use that answer and don't ask
   again. If they say no, go on without AgentTask and don't ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the contract check or offer draft as delivered, and
   the open questions or next steps; write "None" if there are none.
4. **Say what was saved,** with its link.

Never put secrets, keys or private customer data in a note, task or comment.
This skill's results can hold personal, legal or financial details. Keep the
note private, and say so in your question. This step changes nothing else in
this skill: it comes after the skill's own result and does not replace any
file or message the skill asks for. If a call to AgentTask fails, say so in
one line and carry on.

## Try it

There are two fictional draft offer letters from Quellbrook Foods, a 700-person food maker with sites in the UK and the US, each with problems planted in it: `examples/quellbrook-uk-operative-offer.md` (a night shift hygiene operative at the Leicester factory) and `examples/quellbrook-us-sales-offer.md` (a remote key account manager in California). When the user says "try it", "show me" or "use the example", ask whether they want the UK or the US example unless they've already said, then read that file, run the check job on it and list every problem you find before writing the corrected version. The answers are in `sample-data/answer-key.md` in the pack's GitHub repo (https://github.com/JordzPope/claude-skills-hr-compliance), outside this skill, so the user can check your work. Use the example's facts only for this; never carry them into a draft of the user's own case.

## Quality checks

- Every term the law requires for this country and place is listed as present, missing or wrong, and every UK principal statement item is due on or before the first day.
- Pay meets the minimum for the place (UK: the 21-and-over rate unless a band is given), and every US exempt salary meets the federal floor and any higher state floor.
- No term takes away a statutory right: UK holiday below 5.6 weeks, sick pay conditions the April 2026 changes removed, charges for protective equipment, deductions without written authority or below the minimum wage; US pay secrecy clauses and overtime waivers.
- Every restrictive covenant is tested against the law of the state or country where the person will work, and one that's void there is marked must fix.
- Nothing in a US document contradicts the at-will statement (a guarantee, a fixed term, "permanent").
- Every issue gives the clause, the rule with its source, must or should, and either replacement wording or "take advice".
- The corrected version holds no name, age, protected characteristic or gendered pronoun for the candidate.

## Guardrails

- The one rule for this pack: Claude drafts and checks the paperwork against the rules. A person confirms the law and makes every call about an employee. This check finds the terms that break or risk breaking the rules. HR confirms the law for the place of work, and a person decides the offer and its terms.
- Personal data: work with "the candidate" and the role. Never paste passports, visas, National Insurance numbers, Social Security numbers, medical information or bank details. Offers and contracts are personal data under UK GDPR and the Data Protection Act 2018; in the US, state privacy laws apply, including the CCPA for California employees and candidates. Follow your organisation's AI policy.
- Fairness: offer the same terms for the same role, and keep wording free of anything tied to a protected characteristic. UK: the Equality Act 2010, including equal pay. US: Title VII and the Equal Pay Act, plus state pay equity law; make every offer conditional on the Form I-9 in the same way for everyone, and never limit a job to US citizens unless a law, regulation or government contract requires it (the anti-discrimination provision of the Immigration and Nationality Act).
- Law: UK: the Employment Rights Act 1996, GOV.UK guidance on contracts and pay, Acas, HMRC for SSP and the minimum wage, and HSE for protective equipment. US: the DOL Wage and Hour Division, the EEOC, the NLRB, the FTC, and the labor department and law of each state and city where the person will work. Check the current versions. This is a draft, never legal advice; take advice from employment counsel on restrictive covenants, exempt classifications and anything contentious.
- No invented facts: pay, dates, benefits and policies come from the user or stay as placeholders. Never promise a term the user hasn't confirmed.
