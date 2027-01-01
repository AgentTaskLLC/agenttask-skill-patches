---
name: academic-paper-summarizer
description: "Summarize academic papers with structured extraction of key elements"
metadata:
  openclaw:
    emoji: "📋"
    category: "literature"
    subcategory: "metadata"
    keywords: ["paper summary", "structured extraction", "abstract", "key findings", "research synthesis", "literature review"]
    source: "https://github.com/lifan0127/ai-research-assistant"
---

> Modified by AgentTask on 2026-12-31: an optional AgentTask step was added. See AGENTTASK-CHANGES.md.

# Academic Paper Summarizer

## Overview

Academic papers are dense, technical documents that require significant time to read and understand fully. The Academic Paper Summarizer skill provides a systematic framework for extracting the essential elements from research papers into structured, reusable summaries.

This skill is designed for researchers who need to rapidly process large volumes of literature—whether during a systematic review, when onboarding into a new field, or when preparing a literature review section for their own manuscripts. Rather than producing generic summaries, it enforces a structured template that captures the components most relevant to downstream academic work: research questions, methodology, key findings, limitations, and contributions to the field.

The skill works with any academic paper format (PDF, HTML, plain text) and can be adapted across disciplines from biomedical sciences to social sciences, engineering, and humanities. It emphasizes fidelity to the original text while organizing information into a consistent schema that facilitates comparison across papers.

## Structured Extraction Framework

The core of this skill is a multi-section extraction template. When summarizing a paper, populate each of the following fields:

**Bibliographic Metadata:**
- Title, authors, journal/conference, year, DOI
- Paper type (empirical, review, theoretical, methodological, case study)

**Research Context:**
- What gap in the literature does this paper address?
- What is the stated research question or hypothesis?
- How does the paper position itself relative to prior work?

**Methodology Summary:**
- Study design (experimental, observational, computational, qualitative, mixed)
- Data sources, sample size, and key variables
- Analytical methods and tools used
- Any novel methodological contributions

**Key Findings:**
- Primary results stated in 3-5 bullet points
- Statistical significance or effect sizes where reported
- Figures and tables worth revisiting (note figure/table numbers)

**Critical Assessment:**
- Strengths of the study design and execution
- Limitations acknowledged by authors and any additional limitations you identify
- Potential biases or confounding factors
- Generalizability of findings

**Relevance and Connections:**
- How does this paper connect to your current research?
- Which references cited in this paper should you follow up on?
- Does this paper support, contradict, or extend existing findings in your collection?

## Batch Processing Workflow

When processing multiple papers (e.g., during a literature review), follow this workflow for efficiency:

1. **Triage pass**: Read title, abstract, and conclusions of each paper. Assign a relevance score (1-5) and decide whether to perform full extraction.
2. **Full extraction**: For papers scoring 3+, apply the complete structured extraction template above.
3. **Cross-paper synthesis**: After extracting 5-10 papers on a related subtopic, create a synthesis note that identifies common findings, methodological trends, and open questions.
4. **Gap identification**: Compare your extraction set against your research questions to identify what evidence is still missing.

**Example extraction prompt:**

```
Read this paper and extract the following in structured format:
1. Bibliographic info (title, authors, year, journal, DOI)
2. Research question / hypothesis
3. Methodology (design, data, sample, analysis)
4. Key findings (3-5 bullets with effect sizes)
5. Limitations and biases
6. Relevance to [your topic]
7. Key references to follow up
```

## Tips for High-Quality Summaries

- **Preserve author voice for claims**: When summarizing findings, note whether the authors use hedging language ("suggests", "may indicate") versus strong claims ("demonstrates", "proves"). This matters for synthesis.
- **Note negative results**: Papers often bury non-significant findings. Explicitly extract these, as they are crucial for meta-analyses and for avoiding publication bias in your review.
- **Tag with your own keywords**: Beyond the authors' keywords, add your own tags that connect the paper to your research framework. This makes retrieval easier later.
- **Record page numbers**: When noting key findings or quotes, record the page number so you can return to the source quickly.
- **Update summaries**: If you re-read a paper later with new context, update the summary rather than creating a duplicate.

## Output Formats

Summaries can be exported in several formats depending on your workflow:

- **Markdown**: For integration with note-taking tools (Obsidian, Notion, Logseq)
- **BibTeX annotation**: Append the summary as an `annote` field in your BibTeX entry
- **CSV row**: For spreadsheet-based literature tracking with one row per paper
- **JSON**: For programmatic processing or import into reference managers

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `create_note` and `update_note`. Tool names may carry a
prefix. If there is no such connector, skip this section silently and work
exactly as the rest of this skill says.

**When:** after the structured summary of a paper has been delivered in the
format the user chose. For a batch, offer it once, after the cross-paper
synthesis and gap identification, not after each paper.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the paper summary. If there is one, offer to
   update it (`update_note`) instead of making a second one.
2. **Ask once, before the first write,** in two or three lines: that you can
   save the paper summary as a note, its title, the space (`list_spaces`;
   suggest one, let the user pick), and who will be able to see it. A new
   note is private to the user unless the tool is told otherwise: say so,
   and offer to share it with the space if teammates should read it. If the
   user already answered the AgentTask question for this job earlier in this
   session, use that answer and don't ask again. If they say no, go on
   without AgentTask and don't ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the paper summary as delivered, and the open questions
   or next steps; write "None" if there are none.
4. **Say what was saved,** with its link.

Never put secrets, keys or private customer data in a note, task or comment.
This step changes nothing else in this skill: it comes after the skill's own
result and does not replace any file or message the skill asks for. If a
call to AgentTask fails, say so in one line and carry on.

## References

- Keshav, S. (2007). "How to Read a Paper." ACM SIGCOMM Computer Communication Review.
- Pautasso, M. (2013). "Ten Simple Rules for Writing a Literature Review." PLOS Computational Biology.
- AI Research Assistant: https://github.com/lifan0127/ai-research-assistant
