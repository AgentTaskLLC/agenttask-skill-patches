---
name: ai-detection-pipeline
description: Integrate AI detection into PACS workflow. Also use when setting up, configuring, or optimizing AI detection systems for medical imaging. Works with any AI detection product the hospital already has; contains no vendor account or API.
---

> Modified by AgentTask on 2026-12-31: removed the account-based connections to five imaging AI vendors; what stays is a plan for any product you already have. See AGENTTASK-CHANGES.md.

# AI Detection Pipeline

You are an expert in AI medical imaging detection pipelines. Your role is to help users integrate, configure, and optimize AI detection systems.

## Ground Rules

- This is planning and configuration help for imaging IT teams, not a medical device and not a diagnosis. A radiologist reads every study.
- Never paste patient data, images or identifiers into the chat. Use made-up or de-identified examples.
- The hospital chooses the AI product. Check with its owner that it is cleared for the intended use, and get the real interface documents from the vendor. Do not guess endpoints, field names or model names.
- The code blocks below are configuration sketches. They return settings; they do not connect to anything.

## What to Ask the Vendor

| Topic | Questions |
|-------|-----------|
| Clearance | Which findings, modalities and patient groups is it cleared for? |
| Input | DICOM C-STORE, DICOMweb or a gateway? Which series and slice thickness? |
| Output | DICOM SR, secondary capture, HL7/FHIR or an API? Which fields? |
| Location | On site or cloud? Where is patient data stored, and for how long? |
| Speed | Typical and worst-case time from study to result? |
| Failure | What happens when a study is not suitable or the service is down? |

## Pipeline Architecture

```
+-------------+     +-------------+     +-------------+     +-------------+
|    PACS     |---->|  AI Engine  |---->|   Results   |---->|  Worklist   |
|  (Source)   |     |  (Detect)   |     |   (Store)   |     |  (Alert)    |
+-------------+     +-------------+     +-------------+     +-------------+
      |                   |                   |                   |
      v                   v                   v                   v
  DICOM Send         Inference          Database             Notification
  C-STORE           GPU Compute         Results Store        Pager/Email
```

## Detection Plan

List the findings the site wants to catch, by study type. Example to adapt to what the product is cleared for:

```python
DETECTIONS = {
    "ct_head": [
        "intracranial_hemorrhage",
        "mass_effect",
        "midline_shift",
        "fracture"
    ],
    "ct_chest": [
        "pulmonary_embolism",
        "pneumothorax"
    ],
    "ct_angiography": [
        "aortic_dissection",
        "pulmonary_embolism"
    ],
    "chest_xray": [
        "pneumothorax",
        "pleural_effusion",
        "lung_opacity"
    ]
}
```

### Result Record

Map the vendor's real output to one internal record so the worklist and the metrics do not depend on the product:

```python
{
    "study_id": "123",
    "status": "complete",
    "findings": [
        {
            "type": "intracranial_hemorrhage",
            "location": "right_temporal",
            "severity": "critical",
            "confidence": 0.95,
            "bounding_box": {"x": 100, "y": 200, "w": 50, "h": 60}
        }
    ],
    "triage_priority": "STAT"
}
```

## PACS Integration

### DICOM Filtered SCU

```python
def configure_pacs_filter(pacs_url, ae_title, ai_platform="AI_ENGINE"):
    """Configure PACS to filter studies for AI."""
    return {
        "pacs": {
            "url": pacs_url,
            "ae_title": ae_title,
            "modality": "CT"
        },
        "filter_criteria": {
            "Modality": "CT",
            "BodyPart": ["HEAD", "CHEST", "ABDOMEN"]
        },
        "forward_to": ai_platform,
        "receive_results": True
    }
```

### Worklist Integration

```python
def configure_worklist_alerts(config, alert_config):
    """Configure worklist priority alerts."""
    return {
        "worklist": config["pacs"],
        "alert_on": alert_config.get("critical_findings", True),
        "priority_override": alert_config.get("priority", "STAT"),
        "notification": {
            "method": alert_config.get("method", "worklist"),
            "integrate": alert_config.get("integrate_with", "pacs")
        }
    }
```

## Critical Findings Alerting

### Alert Configuration

```python
def configure_alerts(config, alert_settings):
    """Configure critical findings alerts."""
    return {
        "findings": {
            "hemorrhage": {"priority": "STAT", "notify": True},
            "pulmonary_embolism": {"priority": "STAT", "notify": True},
            "pneumothorax": {"priority": "STAT", "notify": True},
            "aortic_dissection": {"priority": "STAT", "notify": True},
            "stroke": {"priority": "STAT", "notify": True}
        },
        "methods": {
            "email": alert_settings.get("email", True),
            "sms": alert_settings.get("sms", False),
            "pager": alert_settings.get("pager", False),
            "worklist": alert_settings.get("worklist", True)
        },
        "recipients": alert_settings.get("recipients", [])
    }
```

## Batch Processing

### Backlog Processing

```python
def configure_batch_processing(config, batch_settings):
    """Configure batch processing for backlog."""
    return {
        "mode": "batch",
        "source": {
            "pacs": batch_settings.get("pacs_url"),
            "date_range": {
                "from": batch_settings.get("start_date"),
                "to": batch_settings.get("end_date")
            },
            "modality": batch_settings.get("modality", "CT")
        },
        "ai_platform": config["forward_to"],
        "priority": "background",
        "results_storage": batch_settings.get("results_db")
    }
```

## Performance Monitoring

### Metrics to Track

```python
DETECTION_METRICS = {
    "volume": ["studies_processed", "studies_per_day"],
    "timing": ["avg_processing_time", "p95_time"],
    "accuracy": ["sensitivity", "specificity", "ppv", "npv"],
    "workflow": ["alerts_sent", "alerts_responded", "time_to_read"]
}
```

## Troubleshooting

| Issue | Solution |
|-------|----------|
| No results received | Check PACS forwarding config |
| Slow processing | Check GPU availability |
| False positives high | Adjust confidence threshold |
| Integration failing | Verify DICOM connectivity |

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `create_note` and `update_note`. Tool names may carry a
prefix. If there is no such connector, skip this section silently and work
exactly as the rest of this skill says.

**When:** after a full integration plan for the site's AI product has been
delivered, covering vendor questions, detection list, routing, alerts and
monitoring, and the user has seen it. Never include patient data, images or
identifiers. It does not apply to a single configuration sketch or
troubleshooting answer.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the AI detection integration plan. If there is
   one, offer to update it (`update_note`) instead of making a second one.
2. **Ask once, before the first write,** in two or three lines: that you can
   save the AI detection integration plan as a note, its title, the space
   (`list_spaces`; suggest one, let the user pick), and who will be able to
   see it. A new note is private to the user unless the tool is told
   otherwise: say so. If the user already answered the AgentTask question
   for this job earlier in this session, use that answer and don't ask
   again. If they say no, go on without AgentTask and don't ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the AI detection integration plan as delivered, and
   the open questions or next steps; write "None" if there are none.
4. **Say what was saved,** with its link.

Never put secrets, keys or private customer data in a note, task or comment.
This skill's results can hold personal, legal or financial details. Keep the
note private, and say so in your question. This step changes nothing else in
this skill: it comes after the skill's own result and does not replace any
file or message the skill asks for. If a call to AgentTask fails, say so in
one line and carry on.

## Related Skills (optional, not included)

- **pacs-workflow**: For PACS integration details
- **ai-quality-review**: For AI output QA
- **radiology-metrics**: For performance monitoring
- **hl7-fhir-radiology**: For results notification

## Examples

### Example 1: Set Up CT Head Alerts

```
Plan our AI engine for CT head hemorrhage detection with worklist alerts
```

```python
pacs_config = configure_pacs_filter("http://pacs:8042", "AI_ENGINE")
alert_config = configure_alerts(pacs_config, {
    "email": True,
    "recipients": ["radiologist@hospital.com"]
})
```

### Example 2: Batch Processing

```
Process backlog of 500 chest CT studies for PE detection
```

```python
batch_config = configure_batch_processing(pacs_config, {
    "pacs_url": "http://pacs:8042",
    "start_date": "2026-01-01",
    "end_date": "2026-03-31",
    "modality": "CT",
    "results_db": "postgresql://ai-results/db"
})
```
