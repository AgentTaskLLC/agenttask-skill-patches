---
name: model-validation
description: Designs and executes validation studies for radiology AI models to ensure clinical reliability and regulatory compliance. Use when user mentions "validate model performance", "external validation", "statistical analysis", "clinical validation", or needs model evaluation.
---

> Modified by AgentTask on 2026-12-31: an optional AgentTask step was added. See AGENTTASK-CHANGES.md.

# Model Validation Skill

## Triggers

- "validate model performance"
- "external validation"
- "statistical analysis"
- "clinical validation"
- "model comparison"
- "regulatory submission"
- "performance benchmarking"
- "fairness audit"

## Parameters

- `validation_type` (required): Type of validation needed
  - `internal` - Retrospective internal dataset
  - `external` - Prospective/out-of-distribution testing
  - `prospective` - Clinical deployment study
  - `regulatory` - FDA/EMA submission prep
  - `fairness` - Subgroup disparity analysis
  - `comparison` - Head-to-head model comparison
- `model_task` (required): Model's intended use
  - `detection` - Sensitivity, specificity, PPV, NPV
  - `segmentation` - Dice, IoU, Hausdorff distance
  - `classification` - Accuracy, AUC, F1 score
  - `regression` - MAE, RMSE, correlation
- `modality` (optional): Imaging modality
- `regulatory_path` (optional): Target clearance pathway

## Validation Framework

### Performance Metrics
| Task | Primary Metrics | Secondary |
|------|-----------------|-----------|
| Detection | Sensitivity, Specificity, AUC | PPV, NPV, FROC |
| Segmentation | Dice, IoU | Hausdorff, ASD |
| Classification | Accuracy, AUC, F1 | Sensitivity, Specificity |
| Regression | MAE, RMSE | Correlation, Bland-Altman |

### Statistical Methods
- Confidence intervals (bootstrap, binominal)
- Significance testing (McNemar, DeLong for AUC)
- Power analysis for sample sizing
- Multiple comparison correction
- Subgroup interaction testing

### Regulatory Standards
- FDA 510(k) predicate comparison
- FDA De Novo requirements
- EU MDR clinical evaluation
- IMDRF clinical evidence framework
- ACR-SIIM AI performance standards

## Output Format

Returns structured JSON with:
- Validation protocol and methodology
- Required sample size with power analysis
- Statistical test selection and rationale
- Results template with standard metrics
- Interpretation guidelines
- Regulatory compliance checklist

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `create_note` and `update_note`. Tool names may carry a
prefix. If there is no such connector, skip this section silently and work
exactly as the rest of this skill says.

**When:** after the structured JSON result has been delivered, with the
validation protocol, sample size, statistical tests and compliance
checklist, and the user has seen it. The step is not part of that JSON. Save
it as a readable document, without patient-level data.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the model validation protocol. If there is one,
   offer to update it (`update_note`) instead of making a second one.
2. **Ask once, before the first write,** in two or three lines: that you can
   save the model validation protocol as a note, its title, the space
   (`list_spaces`; suggest one, let the user pick), and who will be able to
   see it. A new note is private to the user unless the tool is told
   otherwise: say so, and offer to share it with the space if teammates
   should read it. If the user already answered the AgentTask question for
   this job earlier in this session, use that answer and don't ask again. If
   they say no, go on without AgentTask and don't ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the model validation protocol as delivered, and the
   open questions or next steps; write "None" if there are none.
4. **Say what was saved,** with its link.

Never put secrets, keys or private customer data in a note, task or comment.
This step changes nothing else in this skill: it comes after the skill's own
result and does not replace any file or message the skill asks for. If a
call to AgentTask fails, say so in one line and carry on.

## Usage Examples

```
validation_type: external
model_task: detection
modality: CT

validation_type: regulatory
model_task: classification
regulatory_path: 510k
```
