---
name: peer-review
description: Conducts structured peer review of scientific manuscripts including methodological evaluation, statistical assessment, clarity analysis, and constructive feedback generation following journal-specific guidelines; trigger when users ask for manuscript critique, reviewer reports, or feedback on research papers.
---

> Modified by AgentTask on 2026-12-31: an optional AgentTask step was added. See AGENTTASK-CHANGES.md.

## When to Trigger

Activate this skill when the user mentions:
- Peer review, manuscript review, referee report
- Reviewer comments, constructive criticism, revision feedback
- Journal submission evaluation, editorial assessment
- Methodological critique, statistical review
- Paper strengths and weaknesses analysis
- Response to reviewers, rebuttal letter

## Step-by-Step Methodology

1. **Initial assessment** - Read the full manuscript. Identify the research question, study design, key findings, and claimed conclusions. Assess whether the paper is within scope for the target journal.
2. **Novelty and significance evaluation** - Determine the contribution relative to existing literature. Is the advance incremental or substantial? Are similar results already published? Check for proper citation of prior work.
3. **Methods evaluation** - Assess study design appropriateness for the research question. Check for adequate controls, sample sizes, blinding, and randomization. Verify that methods are described with sufficient detail for replication.
4. **Statistical review** - Verify appropriate statistical tests for data type and design. Check for multiple comparison corrections. Assess effect sizes (not just p-values). Look for signs of p-hacking or selective reporting. Verify that assumptions of statistical tests are met.
5. **Results assessment** - Check that results directly address the stated aims. Verify figures and tables are accurate, well-labeled, and consistent with text. Look for cherry-picking or over-interpretation of data.
6. **Discussion evaluation** - Assess whether conclusions are supported by the data. Check for appropriate caveats and limitations. Evaluate whether alternative interpretations are considered.
7. **Generate structured review** - Organize feedback into: (a) Summary of the paper, (b) Major concerns (issues that must be addressed), (c) Minor concerns (suggestions for improvement), (d) Optional comments (stylistic or presentational). Be specific, constructive, and provide actionable suggestions.

## Review Structure Template

- **Summary**: 3-4 sentences describing what the paper does and finds
- **Major concerns**: Numbered list of significant issues affecting validity or interpretation
- **Minor concerns**: Numbered list of smaller issues and suggestions
- **Questions for authors**: Specific clarifications needed
- **Overall recommendation**: Accept / Minor revision / Major revision / Reject (with justification)

## Output Format

- Structured reviewer report following the template above.
- Each concern should cite specific sections, figures, or page numbers.
- Suggestions should be actionable ("Consider adding X" rather than "This is wrong").
- Separate methodological, statistical, and presentational issues.

## Quality Checklist

- [ ] Full manuscript read before writing review
- [ ] Summary accurately represents the paper's claims
- [ ] Major concerns are truly significant (not stylistic preferences)
- [ ] Statistical methods evaluated for appropriateness
- [ ] Constructive tone maintained throughout (critique the work, not the authors)
- [ ] Specific references to text, figures, and tables provided
- [ ] Alternative approaches suggested where methods are criticized
- [ ] Conflict of interest and bias in review self-assessed
- [ ] Recommendation consistent with the severity of concerns raised

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `create_note` and `update_note`. Tool names may carry a
prefix. If there is no such connector, skip this section silently and work
exactly as the rest of this skill says.

**When:** after the structured reviewer report has been delivered with its
concerns, questions and recommendation, and the user has seen it. If the
manuscript was received in confidence for a journal, say so in the question
and go on only if the journal's rules allow the report to be stored there.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the reviewer report. If there is one, offer to
   update it (`update_note`) instead of making a second one.
2. **Ask once, before the first write,** in two or three lines: that you can
   save the reviewer report as a note, its title, the space (`list_spaces`;
   suggest one, let the user pick), and who will be able to see it. A new
   note is private to the user unless the tool is told otherwise: say so. If
   the user already answered the AgentTask question for this job earlier in
   this session, use that answer and don't ask again. If they say no, go on
   without AgentTask and don't ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the reviewer report as delivered, and the open
   questions or next steps; write "None" if there are none.
4. **Say what was saved,** with its link.

Never put secrets, keys or private customer data in a note, task or comment.
This skill's results can hold personal, legal or financial details. Keep the
note private, and say so in your question. This step changes nothing else in
this skill: it comes after the skill's own result and does not replace any
file or message the skill asks for. If a call to AgentTask fails, say so in
one line and carry on.
