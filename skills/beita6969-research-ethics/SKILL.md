---
name: research-ethics
description: Guides research ethics compliance including IRB protocol preparation, informed consent document drafting, research integrity standards, data management plans, and ethical considerations for human/animal subjects; trigger when users discuss IRB, ethical approval, consent forms, or responsible conduct of research.
---

> Modified by AgentTask on 2026-12-31: an optional AgentTask step was added. See AGENTTASK-CHANGES.md.

## When to Trigger

Activate this skill when the user mentions:
- IRB (Institutional Review Board), ethics committee approval
- Informed consent, assent forms, consent waivers
- Human subjects research, vulnerable populations
- IACUC, animal research protocols, the 3Rs
- Research integrity, fabrication, falsification, plagiarism
- Data management plans, data sharing obligations
- Conflicts of interest, dual-use research
- HIPAA, GDPR, data privacy in research

## Step-by-Step Methodology

1. **Determine regulatory framework** - Identify applicable regulations: Common Rule (45 CFR 46) for US federally funded human research, FDA regulations for clinical trials, IACUC guidelines for animal research. Determine if international guidelines apply (Declaration of Helsinki, ICH-GCP).
2. **Risk assessment** - Classify research risk level: exempt, expedited, or full board review. Identify potential physical, psychological, social, legal, and economic risks to participants. Evaluate risk-benefit ratio.
3. **Protocol development** - Draft IRB protocol including: study objectives, design and procedures, participant population and recruitment methods, inclusion/exclusion criteria, risks and benefits, data security measures, and compensation plans.
4. **Informed consent preparation** - Write consent documents at appropriate reading level (8th grade for general populations). Include: purpose, procedures, risks, benefits, alternatives, confidentiality protections, voluntary participation statement, and contact information. Address special populations (children require assent + parental consent, prisoners, cognitively impaired).
5. **Data protection planning** - Develop data management plan addressing: identifiable vs. de-identified data, encryption and storage, access controls, retention period, sharing and archival policies. Ensure HIPAA compliance for health data, GDPR for EU participants.
6. **Research integrity framework** - Establish responsible conduct practices: proper authorship attribution (ICMJE criteria), conflict of interest disclosure, data integrity protocols, record keeping standards, and procedures for reporting misconduct.
7. **Ongoing compliance** - Plan for: annual continuing review, adverse event reporting, protocol amendments, audit readiness, participant withdrawal procedures, and study closure.

## Key Resources

- **OHRP (Office for Human Research Protections)** - Federal guidance documents
- **Belmont Report** - Foundational ethical principles
- **CIOMS Guidelines** - International ethical guidelines
- **ARRIVE Guidelines** - Animal research reporting standards
- **NIH Data Management and Sharing Policy** - Data sharing requirements

## Output Format

- IRB protocol as a structured document with all required sections.
- Informed consent forms with proper formatting and reading level.
- Risk assessment as a table: risk category, likelihood, severity, mitigation strategy.
- Data management plan following funder-specific templates (NIH, NSF).
- Ethics checklist for study-specific considerations.

## Quality Checklist

- [ ] Applicable regulatory framework identified and cited
- [ ] Risk level classification justified
- [ ] Informed consent written at appropriate reading level
- [ ] Vulnerable population protections addressed if applicable
- [ ] Data security measures commensurate with data sensitivity
- [ ] Confidentiality and anonymization procedures specified
- [ ] Conflict of interest disclosures complete
- [ ] Adverse event reporting procedures defined
- [ ] Cultural sensitivity considered in consent and recruitment materials

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `create_note` and `update_note`. Tool names may carry a
prefix. If there is no such connector, skip this section silently and work
exactly as the rest of this skill says.

**When:** after the document the user asked for (the IRB protocol, consent
form, risk assessment or data management plan) has been delivered and the
user has seen it. Skip it when the user only asked a question about the
rules. The note does not replace the submission to the ethics board.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the ethics document. If there is one, offer to
   update it (`update_note`) instead of making a second one.
2. **Ask once, before the first write,** in two or three lines: that you can
   save the ethics document as a note, its title, the space (`list_spaces`;
   suggest one, let the user pick), and who will be able to see it. A new
   note is private to the user unless the tool is told otherwise: say so. If
   the user already answered the AgentTask question for this job earlier in
   this session, use that answer and don't ask again. If they say no, go on
   without AgentTask and don't ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the ethics document as delivered, and the open
   questions or next steps; write "None" if there are none.
4. **Say what was saved,** with its link.

Never put secrets, keys or private customer data in a note, task or comment.
This skill's results can hold personal, legal or financial details. Keep the
note private, and say so in your question. This step changes nothing else in
this skill: it comes after the skill's own result and does not replace any
file or message the skill asks for. If a call to AgentTask fails, say so in
one line and carry on.
