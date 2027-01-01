---
name: employee-privacy-notice
description: Drafts or checks a plain-language privacy notice for staff that says what personal information an employer collects about employees and workers, why, the lawful basis in the UK, who sees it, how long it is kept and what rights people have. Covers a UK GDPR staff privacy notice, a California notice at collection under the CCPA, electronic monitoring and biometric notices where a US state requires them, and a short notice for staff in other states. Use when an HR manager, HR adviser, data protection lead or people operations lead asks for an employee privacy notice, a staff or workforce privacy notice, an HR privacy policy, a CCPA employee notice or notice at collection, a monitoring notice for staff, a biometric consent notice, or a check of an existing staff privacy notice.
---

> Modified by AgentTask on 2026-12-31: an optional AgentTask step was added. See AGENTTASK-CHANGES.md.

# Employee Privacy Notice

Produces the notice that tells staff, in plain words, what information the organisation holds about them, why, who sees it, how long it's kept and what they can do about it, plus the extra notices some US states require for monitoring and biometrics. Or checks a notice someone has already written. It turns a data map and a retention schedule into something a production operative or a sales rep can read in five minutes.

**Data rule, before anything else:** never put real employees' names or identifying data into the chat: no names, employee or payroll numbers, National Insurance or Social Security numbers, passport, visa or share code details, tax references, dates of birth, home addresses, contact or bank details, and no health information. Replace people with made-up labels (A, B, C) and work from roles, counts, dates and document titles. If any of this appears in what the user shares, don't repeat it or work from it: say so plainly, ask them to remove it (start a new chat if their tool can't delete it), and carry on with labels.

## When to use

- "We need a privacy notice for staff. Ours dates from 2018."
- "Write a CCPA notice at collection for our California employees."
- "We're adding CCTV and vehicle tracking. What do we tell staff?"
- "Check our employee privacy notice against UK GDPR."
- "Do our New York remote staff need a monitoring notice?"

Wrong tool for answering a request from an employee for their data or file (use Records Request Response) or for setting retention periods (use Record Retention Schedule).

## Inputs

Ask once for anything missing. Defaults in brackets.

1. **Essential: where your staff work:** UK (England, Scotland and Wales; say if Northern Ireland), US (federal plus the states where you have employees), or both. [no default; ask]
2. **Essential:** what you collect and use about staff at each stage: hiring, employment, pay and benefits, absence and leave, performance and conduct, health and safety, monitoring (CCTV, email, internet and device monitoring, vehicle tracking, call recording), biometrics (fingerprint, hand or face clocking) and leaving. Attach your current notice, record of processing or data map if you have one. [Claude prompts with the checklist in step 4]
3. Who you share it with: payroll, pension and benefits providers, insurers, occupational health, background screening, tax authorities, group companies. [payroll, pension and benefits providers, tax authorities and your IT providers]
4. How long you keep each category, or your retention schedule. [no schedule: the legal minimums in the rules file, each marked "to confirm"]
5. Who staff contact, whether you have a data protection officer, and whether any staff information leaves the country. [the HR inbox; no data protection officer; no transfers]

Never ask for real employee records. The notice describes categories ("bank details"), never anyone's actual data.

## Steps

Numbers in square brackets in these steps and the Quality checks are defaults. Use the user's own figure if they give one; otherwise use the default without asking.

1. Read what the user has given, including any attached notice, data map or record of processing. If they've given an existing notice, this is a check job: run the Quality checks on it, list every problem with where it sits and why it matters, then write the corrected notice.
2. Ask for missing essentials in one message, five questions at most, showing the defaults. If they say "just draft it", use the defaults and list the assumptions, but still ask where staff work, because it has no default.
3. Read `rules/uk.md` for UK staff, `rules/us.md` for US staff, or both if staff work in both countries, and then produce separate UK and US notices. Write each in that country's spelling and terms (UK: organisation, holiday, National Insurance number; US: organization, PTO or vacation, Social Security number). For US staff, check federal rules and then each state where staff work.
4. Build the data map: one row per category of information, with examples, where it comes from (the person, managers, systems, or third parties such as referees, background screening or occupational health), what it's used for, who sees it inside and outside the organisation, and how long it's kept. Check the user's list against these common categories so nothing is missed: identity and contact; right to work; pay, tax and bank; pension and benefits; absence and leave; health and adjustments; performance and conduct; training; equality monitoring; background and criminal record checks; driving licences; monitoring; biometrics; building access logs; photos; emergency contacts; references; leaving.
5. Give each use its legal footing.
   - **UK:** a lawful basis for each purpose: contract, legal obligation or legitimate interests (say what the interest is). Use consent only where staff have a free choice and can say no with no effect on them, such as a photo on the website. Health, biometrics used to identify people, equality monitoring and trade union membership are special category data: add the UK GDPR Article 9 condition with the Data Protection Act 2018 Schedule 1 condition, and check there's an appropriate policy document. Criminal record information needs a Schedule 1 condition too.
   - **US:** a business purpose for each category. For California employees, list sensitive personal information as its own category (Social Security, driver's licence and passport numbers, account log-ins and financial account details, precise location, health, biometrics, racial or ethnic origin, union membership, message contents) and say whether it's used only for the permitted purposes.
6. Describe each kind of monitoring in its own row: what, where and when, why, who looks at it and how long it's kept. UK: follow the ICO guidance on monitoring workers: tell staff, keep it necessary and proportionate, and do a data protection impact assessment where it's likely to be high risk. Covert monitoring is for exceptional cases only and needs its own decision by a person. US: add the separate notice a state requires, such as New York's electronic monitoring notice with its acknowledgement.
7. Handle biometrics on their own. UK: special category data when used to identify people; offer an alternative such as a card or PIN, and do an impact assessment. US: Illinois requires written notice, a written release before collection and a public retention policy; Texas requires notice and consent. Draft the notice and release as a separate document.
8. Give every category a retention period ("six years after you leave") or the rule that sets it. Use the legal minimums in the rules file as floors and mark the rest "to confirm from your retention schedule". "As long as necessary" fails.
9. Name each right with one plain sentence on what it means at work and how to use it. UK: access (reply within one month), correction, deletion, restriction, objection, portability, rights about decisions made only by computer, withdrawing consent, and complaining to the organisation and then the ICO. California: to know and access, delete, correct, opt out of sale or sharing, limit the use of sensitive information, and no retaliation, with at least two ways to make a request and the response times. Other states: what state law gives, such as personnel file access, and how to ask.
10. Write it in plain words: a summary of five lines at most first, then the detail; "we" and "you"; short sentences; tables for categories, monitoring and retention; about reading age 12. Explain any legal term the first time it appears.
11. Say when and how staff get it. UK: to new starters with the offer, to current staff, and before any new use of their information starts. US: the California notice at or before collection, so with the offer; the full privacy policy reviewed every [12] months; New York's monitoring notice at hire, acknowledged and posted at work.
12. Run the Quality checks and fix what fails.
13. Present the notice, then **Assumptions** and **Check before you use it**: the data map against what IT, payroll and site managers actually run, each retention period, each recipient, any transfers abroad, and whether the CCPA applies to your business.
14. Offer a .docx, a one-page summary for noticeboards, the Record Retention Schedule to settle the periods, or the Handbook Policy Review for the monitoring and IT policies.

## Output format

Use the template in `templates/privacy-notice.md`. Part A is the UK staff privacy notice. Part B holds the US notices: the California notice at collection, the monitoring and biometric notices where a state requires them, and a short notice for staff in other states. When staff work in both countries, produce both parts, each in its own spelling. Keep the UK notice to about four pages and the California notice to about two, with the summary on the first page.

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `create_note` and `update_note`. Tool names may carry a
prefix. If there is no such connector, skip this section silently and work
exactly as the rest of this skill says.

**When:** after step 14, once the finished notice, its assumptions and the
"Check before you use it" list have been shown and the user has answered the
offer of other formats. Skip it for a run on the fictional Quellbrook
example.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the staff privacy notice. If there is one,
   offer to update it (`update_note`) instead of making a second one.
2. **Ask once, before the first write,** in two or three lines: that you can
   save the staff privacy notice as a note, its title, the space
   (`list_spaces`; suggest one, let the user pick), and who will be able to
   see it. A new note is private to the user unless the tool is told
   otherwise: say so, and offer to share it with the space if teammates
   should read it. If the user already answered the AgentTask question for
   this job earlier in this session, use that answer and don't ask again. If
   they say no, go on without AgentTask and don't ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the staff privacy notice as delivered, and the open
   questions or next steps; write "None" if there are none.
4. **Say what was saved,** with its link.

Never put secrets, keys or private customer data in a note, task or comment.
This step changes nothing else in this skill: it comes after the skill's own
result and does not replace any file or message the skill asks for. If a
call to AgentTask fails, say so in one line and carry on.

## Try it

`examples/quellbrook-uk-privacy-notice-draft.md` and `examples/quellbrook-us-privacy-notice-draft.md` are draft staff privacy notices, with notes on what the company actually collects, from Quellbrook Foods, a fictional 700-person food maker with a factory and head office in Leicester, a distribution centre in Columbus, Ohio, a Chicago office and remote sales staff in five US states. Each has problems planted in it. When the user says "try it", "show me" or "use the example", ask whether they want the UK or the US example unless they've already said, then read that file, run the check job on it and list every problem you find before writing the corrected version. The answers are in `sample-data/answer-key.md` in the pack's GitHub repo (https://github.com/JordzPope/claude-skills-hr-compliance), outside this skill, so the user can check your work. Use the example's facts only for this; never carry them into a draft of the user's own case.

## Quality checks

- Every category of information the user says they collect appears in the notice, including monitoring (CCTV, devices, email, internet, vehicle tracking, call recording) and biometrics wherever they're used.
- UK: every purpose has a lawful basis, consent is used only where staff have a free choice, and every special category and criminal record item has its extra condition. California: sensitive personal information is listed as its own category.
- Every category has a retention period or the rule that sets it; "as long as necessary", "as required by law" or "in line with our policy" without a period fails.
- Every right is named and explained in a sentence, with how to use it and the response time. The UK notice says how to complain to the organisation and the ICO; the California notice says staff won't face retaliation for using their rights.
- Every recipient is named by type, and any transfer of UK staff information outside the UK names its safeguard.
- Every monitoring or biometric use that a state law covers has the notice, acknowledgement or written release that law requires, and the UK notice explains monitoring as the ICO guidance expects.
- The notice opens with a short summary, explains any legal term it uses and reads at about age 12.

## Guardrails

- The one rule for this pack: Claude drafts and checks the paperwork against the rules. A person confirms the law and makes every call about an employee. This notice describes how the organisation uses staff information. A person confirms the law, signs off that it matches what actually happens, and decides every request or complaint a member of staff makes about their data.
- Personal data: describe categories, never real records, and work from a data map, never from an export of employee data. UK GDPR and the Data Protection Act 2018 cover UK staff; state privacy laws such as the CCPA cover California employees. Follow your organisation's AI policy, and never paste passports, visas, National Insurance or Social Security numbers, medical information or bank details.
- Fairness: give everyone in the same country or state the same notice and the same rights, including remote staff and agency workers whose information you hold. Equality monitoring is voluntary, kept apart and used only in aggregate, never in a decision about a person (Equality Act 2010). In the US, keep medical information confidential and apart from the personnel file (ADA), and never let monitoring or equality data feed decisions it doesn't bear on (Title VII). Never infer protected characteristics from other data.
- Law: UK sources are UK GDPR, the Data Protection Act 2018 and the changes the Data (Use and Access) Act 2025 is bringing in stages, with the ICO's guidance on the right to be informed and on monitoring workers. US sources are the CCPA and its regulations (California Privacy Protection Agency, California Attorney General), New York Civil Rights Law section 52-c, the Illinois Biometric Information Privacy Act, the EEOC on medical confidentiality and the FTC on background checks. Check the current version. This is a draft and never legal advice; take advice from your data protection officer, privacy counsel or employment counsel on anything contentious, monitoring and biometrics above all.
- No invented facts: categories, recipients, periods, safeguards and contacts come from the user or stay as placeholders, and any lawful basis or period Claude proposes is marked proposed.
