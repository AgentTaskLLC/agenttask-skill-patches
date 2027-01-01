---
name: radiology-research
description: Access and synthesize medical imaging research literature. Use when user mentions "recent research on", "literature review", "published studies", "evidence for", or needs to find relevant research.
---

> Modified by AgentTask on 2026-12-31: an optional AgentTask step was added. See AGENTTASK-CHANGES.md.

# Radiology Research Skill

## Triggers

- "recent research on"
- "literature review"
- "published studies"
- "evidence for"
- "systematic review"
- "clinical trials"
- "accuracy metrics"
- "what does the evidence say"

## Parameters

- `research_type` (required): Type of research query
  - `recent_papers` - Latest publications
  - `evidence_summary` - Synthesized evidence
  - `accuracy_metrics` - Performance benchmarks
  - `guidelines_review` - Professional society guidelines
  - `clinical_trials` - Ongoing trials
  - `systematic_review` - Comprehensive literature review
- `topic` (required): Research topic or clinical question
- `time_range` (optional): Publication date filter (e.g., last 2 years)
- `modality` (optional): Specific imaging modality

## Research Quality Levels

| Level | Evidence Type |
|-------|--------------|
| 1 | Randomized controlled trials, meta-analyses |
| 2 | Cohort studies, case-control |
| 3 | Case series, expert opinion |
| 4 | Anecdotal reports |

## Key Research Areas

### AI/ML in Radiology
- Diagnostic accuracy studies
- Performance benchmarking
- External validation results
- Clinical implementation outcomes

### Imaging Techniques
- Protocol optimization
- New sequence development
- Contrast agent innovations
- Dose reduction techniques

### Clinical Applications
- Screening effectiveness
- Diagnostic accuracy by condition
- Treatment monitoring
- Prognostic imaging markers

## Literature Sources

- PubMed/MEDLINE (primary)
- RSNA Radiology (journal)
- Academic Radiology (journal)
- European Radiology (journal)
- arXiv (preprints)
- ClinicalTrials.gov (trials)

## Output Format

Returns structured JSON with:
- Citation list with relevance scores
- Key findings summary
- Accuracy metrics (sensitivity, specificity, AUC)
- Study quality indicators
- Clinical applicability notes

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `create_note` and `update_note`. Tool names may carry a
prefix. If there is no such connector, skip this section silently and work
exactly as the rest of this skill says.

**When:** after the structured JSON result has been delivered, with
citations, key findings and study quality, and the user has seen it. The
step is not part of that JSON. Save it as a readable summary that keeps
every citation.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the literature summary. If there is one, offer
   to update it (`update_note`) instead of making a second one.
2. **Ask once, before the first write,** in two or three lines: that you can
   save the literature summary as a note, its title, the space
   (`list_spaces`; suggest one, let the user pick), and who will be able to
   see it. A new note is private to the user unless the tool is told
   otherwise: say so, and offer to share it with the space if teammates
   should read it. If the user already answered the AgentTask question for
   this job earlier in this session, use that answer and don't ask again. If
   they say no, go on without AgentTask and don't ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the literature summary as delivered, and the open
   questions or next steps; write "None" if there are none.
4. **Say what was saved,** with its link.

Never put secrets, keys or private customer data in a note, task or comment.
This step changes nothing else in this skill: it comes after the skill's own
result and does not replace any file or message the skill asks for. If a
call to AgentTask fails, say so in one line and carry on.

## Usage Examples

```
research_type: recent_papers
topic: deep learning chest X-ray pneumonia
time_range: last_2_years

research_type: evidence_summary
topic: MRI vs CT for appendicitis diagnosis
modality: CT, MRI
```

## Integration

Links to:
- pubmed-search for detailed literature access
- guideline-integration for society recommendations
- cross-reference-linking for related cases
