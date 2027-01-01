---
name: "mfg-oee-analysis"
description: "Calculate and diagnose Overall Equipment Effectiveness (OEE) by decomposing into Availability, Performance, and Quality rates. Use this skill when the user needs to measure production line efficiency, identify equipment losses, benchmark manufacturing performance, or justify capital investment — even if they say 'why is our output low', 'machine utilization report', 'production efficiency', or 'how much capacity are we losing'."
metadata:
  category: "WP-03 製造業"
  tags: ["manufacturing", "oee", "production-efficiency"]
---

> Modified by AgentTask on 2026-12-31: an optional AgentTask step was added. See AGENTTASK-CHANGES.md.

# OEE Analysis

## Framework

```
IRON LAW: OEE = Availability × Performance × Quality

OEE is a MULTIPLICATIVE metric. 90% × 90% × 90% = 72.9%, not 90%.
Each factor compounds the loss. World-class OEE is 85%+. Most plants
operate at 60-65%. Knowing the TOTAL is useless — you must decompose
to find which factor is dragging performance down.
```

### The Three Factors

| Factor | Formula | Measures | Loss Categories |
|--------|---------|----------|----------------|
| **Availability** | Run Time / Planned Production Time | Uptime vs downtime | Equipment failures, changeovers, material shortages |
| **Performance** | (Ideal Cycle Time × Total Count) / Run Time | Actual speed vs design speed | Minor stops, slow running, idling |
| **Quality** | Good Count / Total Count | Yield, first-pass quality | Defects, rework, scrap, startup rejects |

### Six Big Losses (mapped to OEE factors)

| Loss | OEE Factor | Example |
|------|-----------|---------|
| 1. Equipment failure | Availability | Machine breakdown, unplanned repair |
| 2. Setup & changeover | Availability | Product changeover, die change, cleaning |
| 3. Idling & minor stops | Performance | Sensor blockage, jam clearing, small adjustments |
| 4. Reduced speed | Performance | Running below rated speed due to wear or material |
| 5. Process defects | Quality | In-process rejects, rework |
| 6. Startup rejects | Quality | Scrap during warm-up, first-article failures |

### Calculation Example

```
Planned Production Time: 480 min (8-hour shift)
Downtime (breakdowns + changeover): 60 min
Run Time: 420 min

Ideal Cycle Time: 1 min/unit
Total Units Produced: 380

Good Units: 360
Defective Units: 20

Availability = 420 / 480 = 87.5%
Performance = (1 × 380) / 420 = 90.5%
Quality = 360 / 380 = 94.7%

OEE = 87.5% × 90.5% × 94.7% = 75.0%
```

### Diagnosis Steps

**Phase 1: Calculate OEE** for each production line/machine
**Phase 2: Identify the weakest factor** (Availability, Performance, or Quality)
**Phase 3: Pareto the losses** within that factor (which specific loss is biggest?)
**Phase 4: Root cause analysis** on the top loss (5 Whys, fishbone)
**Phase 5: Improve** and remeasure

### Benchmarks

| OEE Level | Rating | Typical |
|-----------|--------|---------|
| > 85% | World-class | Top manufacturers |
| 60-85% | Typical | Room for improvement |
| 40-60% | Low | Significant losses, urgent action needed |
| < 40% | Critical | Equipment or process fundamentally broken |

## Output Format

```markdown
# OEE Report: {Production Line}

## OEE Summary
| Factor | Value | Benchmark | Status |
|--------|-------|-----------|--------|
| Availability | {%} | >90% | 🟢/🟡/🔴 |
| Performance | {%} | >95% | 🟢/🟡/🔴 |
| Quality | {%} | >99% | 🟢/🟡/🔴 |
| **OEE** | **{%}** | **>85%** | 🟢/🟡/🔴 |

## Loss Breakdown
| Loss | Minutes Lost | % of Total Loss | Priority |
|------|-------------|----------------|---------|
| {loss type} | {min} | {%} | 1/2/3 |

## Root Cause (Top Loss)
{5 Whys or fishbone analysis}

## Improvement Plan
| Action | Target Impact | Timeline | Owner |
|--------|-------------|----------|-------|
| {action} | +{X%} OEE | {weeks} | {who} |
```

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `list_task_groups`, `create_note`, `create_task`,
`create_subtask` and `link_entities`. Tool names may carry a prefix. If
there is no such connector, skip this section silently and work exactly as
the rest of this skill says.

**When:** after the OEE report for the line or machine has been delivered
with its loss breakdown, root cause and improvement plan, and the user has
seen it.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the OEE report and for a task about the same
   work. If either exists, show it and offer to update or reuse it.
2. **Ask once, for both, before the first write,** in two or three lines:
   that you can save the OEE report as a note and create one task with one
   subtask for each of the improvement actions, linked to the note; the
   space and group (`list_spaces`, `list_task_groups`; suggest one, let the
   user pick); and who will be able to see the note. A new note is private
   to the user unless the tool is told otherwise: say so, and offer to share
   it with the space if teammates should read it. The user may take one part
   and drop the other. If they already answered the AgentTask question for
   this job earlier in this session, use that answer and don't ask again. If
   they say no, go on without AgentTask and don't ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the OEE report as delivered, and the open questions or
   next steps; write "None" if there are none.
4. **Create the task** (`create_task`, then `create_subtask` for each of the
   improvement actions, in the order and with the titles used in the OEE
   report), with one sentence on the goal in its description, and link the
   note to it (`link_entities`). When reusing a task, add only the subtasks
   it lacks. If the note is private and the task is not, say so: teammates
   who open the task cannot read the note.
5. **Leave everything open.** Don't assign, start or close anything.
6. **Say what was saved, created and linked,** with codes or links.

Never put secrets, keys or private customer data in a note, task or comment.
This step changes nothing else in this skill: it comes after the skill's own
result and does not replace any file or message the skill asks for. If a
call to AgentTask fails, say so in one line and carry on.

## Gotchas

- **OEE is per machine, not per plant**: Plant-level OEE averages hide that one machine at 95% and another at 45% average to 70%. Analyze individually.
- **Planned downtime is excluded**: OEE measures losses against PLANNED production time. Scheduled maintenance, no-production shifts, and planned shutdowns are excluded from the denominator.
- **100% OEE is not the goal**: It would mean zero changeovers, zero defects, running at max speed 100% of the time. Pursuing 100% can increase costs (e.g., never doing preventive maintenance). Target 85%+ for critical lines.
- **Data collection is the real challenge**: Manual OEE tracking is inaccurate. Invest in automated data collection (sensors, MES integration) for reliable measurement.

## References

- For TPM (Total Productive Maintenance) methodology, see `references/tpm.md`
- For automated OEE data collection, see `references/oee-automation.md`
