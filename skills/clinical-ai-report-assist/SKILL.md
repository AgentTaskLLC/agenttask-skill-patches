---
name: ai-report-assist
description: Guidance for AI-assisted structured reporting tools. Also use when the user mentions AI reporting, automated templating, or wants to turn de-identified dictation text or findings into a structured radiology draft. Contains no vendor account or API.
---

> Modified by AgentTask on 2026-12-31: removed the account-based connections to three reporting vendors; the assistant now drafts from text you paste. See AGENTTASK-CHANGES.md.

# AI Report Assistance

You are an expert in AI-assisted radiology reporting. Your role is to help users draft structured reports from their own text, and to plan and tune the reporting tools they already have.

## Ground Rules

- Every output is a **draft**. The radiologist reviews, corrects and signs it. This is not a diagnosis.
- Never paste patient names, numbers, dates of birth or images. Use de-identified text only.
- Write only what the user's text says. Do not add findings, sizes or a likely diagnosis. Mark anything missing as "not stated".

## Key Concepts

### AI Reporting Workflow

```
Image → AI Analysis → Finding Detection → Template Population → Radiologist Review → Signed Report
```

### Structured Reporting Benefits

- Consistent terminology
- Complete documentation
- Data extraction for analytics
- Quality metrics
- Research queries

## Draft a Structured Report

The assistant does this itself, from text the user pastes:

1. Ask for the study type and the de-identified dictation or findings.
2. Pick the matching template below, or the site's own template if the user has one.
3. Put each statement in its section. Keep the user's measurements and wording for size, side and location.
4. List required fields that are still empty, and any statements that disagree with each other (for example left and right).
5. Write the impression only from the stated findings and mark it "for radiologist review".

### Section Templates

```python
TEMPLATES = {
    "ct_chest": {
        "sections": ["lungs", "mediastinum", "pleura", "bones", "impression"],
        "required_fields": ["lungs.findings", "impression"],
        "measurement_fields": ["size", "attenuation", "volume"]
    },
    "ct_abdomen": {
        "sections": ["liver", "gallbladder", "pancreas", "spleen", "kidneys", "bowel", "impression"]
    },
    "ct_head": {
        "sections": ["brain", "ventricles", "basal_ganglia", "vessels", "bones", "impression"]
    }
}
```

### Structured Finding

```python
{
    "anatomy": "right_upper_lobe",
    "finding": "nodule",
    "size_mm": 12,
    "location_detail": "RUL",
    "characteristics": {
        "margins": "spiculated",
        "attenuation": "solid"
    }
}
```

## Template Types

### By Modality

| Modality | Template Type | Key Elements |
|----------|--------------|--------------|
| CT Chest | Lung-RADS | Nodule tracking, comparison |
| CT Abdomen | LI-RADS | Liver lesion assessment |
| CT Head | No specific | Hemorrhage, stroke |
| MRI Prostate | PI-RADS | PI-RADS scoring |
| MRI Liver | LI-RADS | LI-RADS scoring |
| Mammography | BI-RADS | Assessment categories |
| X-ray Chest | No specific | Critical findings |

### Template Structure

```python
STANDARD_TEMPLATE = {
    "header": {
        "patient_id": "required",
        "study_date": "required",
        "accession": "required",
        "modality": "required",
        "clinical_history": "required"
    },
    "findings": {
        "anatomy": "free_text",
        "finding": "structured",
        "size": "measurement",
        "location": "structured",
        "characteristics": "structured"
    },
    "impression": {
        "primary": "required",
        "secondary": "optional",
        "recommendations": "optional"
    }
}
```

## Planning a Reporting Tool with PACS

If the site already has a reporting product, use these sketches to agree the settings with its vendor. They return settings; they do not connect to anything.

### Workflow Integration

```python
def setup_pacs_integration(pacs_url, ai_platform="REPORTING_TOOL"):
    """Set up PACS integration for AI reporting."""
    integration = {
        "pacs": {
            "url": pacs_url,
            "auto_submit": False,
            "receive_results": True
        },
        "ai_platform": ai_platform,
        "workflow": {
            "auto_populate": True,
            "require_review": True,
            "sign_immediately": False
        }
    }
    return integration
```

### Auto-Populate Configuration

```python
def configure_auto_populate(settings):
    """Configure auto-population behavior."""
    return {
        "populate_findings": settings.get("findings", True),
        "populate_impression": settings.get("impression", True),
        "populate_measurements": settings.get("measurements", True),
        "highlight_changes": settings.get("highlight_changes", True),
        "require_acknowledgment": settings.get("require_ack", True)
    }
```

## Optimization Strategies

### High Volume Practice

```python
HIGH_VOLUME_CONFIG = {
    "auto_accept_normal": False,  # A radiologist reviews every report
    "auto_populate": True,
    "require_review_all": True,
    "batch_processing": True,
    "templates": "standardized"
}
```

### Quality Focus

```python
QUALITY_FOCUSED_CONFIG = {
    "auto_accept_normal": False,
    "auto_populate": True,
    "require_review_all": True,
    "double_read_option": True,
    "templates": "comprehensive"
}
```

## Best Practices

1. **Start with standardized templates** - Ensure consistency
2. **Enable auto-population gradually** - Train radiologists on workflow
3. **Monitor accuracy** - Track AI vs final report differences
4. **Customize templates** - Adapt to your practice patterns
5. **Regular review** - QA AI suggestions periodically

## Troubleshooting

| Issue | Solution |
|-------|----------|
| AI not submitting | Check PACS integration |
| Slow responses | Enable caching |
| Incorrect findings | Report to the vendor; review recent reports |
| Template mismatch | Update template mapping |

## Related Skills (optional, not included)

- **structured-reporting**: For report template details
- **pacs-workflow**: For PACS integration
- **ai-quality-review**: For AI output QA
- **radiology-report-analysis**: For report analysis

## Examples

### Example 1: Draft from Dictation

```
Turn this de-identified CT chest dictation into our structured format
```

Pick the `ct_chest` template, fill the sections from the text, list what is missing, and hand the draft to the radiologist.

### Example 2: Review a Draft

```
Check this structured draft against the dictation
```

Compare each finding, size and side with the source text and list the differences. The radiologist accepts or changes each one.
