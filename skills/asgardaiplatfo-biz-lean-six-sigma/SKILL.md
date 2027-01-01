---
name: "biz-lean-six-sigma"
description: "Apply Lean and Six Sigma principles to eliminate waste and reduce process variation. Use this skill when the user needs to improve operational efficiency, identify the seven wastes (TIMWOOD), run DMAIC improvement projects, or streamline workflows — even if they say 'our process is too slow', 'where are we wasting resources', or 'how do we reduce defects'."
metadata:
  category: "WP-16 商學院—營運"
  tags: ["operations", "lean", "six-sigma", "process-improvement"]
---

> Modified by AgentTask on 2026-12-31: an optional AgentTask step was added. See AGENTTASK-CHANGES.md.

# Lean Six Sigma

## Overview

Lean eliminates waste (non-value-adding activities). Six Sigma reduces variation (defects and inconsistency). Combined, they improve speed AND quality. Lean answers "are we doing unnecessary things?" Six Sigma answers "are we doing necessary things consistently?"

## Framework

```
IRON LAW: Value Is Defined by the CUSTOMER, Not the Producer

An activity adds value ONLY if: (1) the customer is willing to pay for it,
(2) it transforms the product/service, AND (3) it's done right the first time.
If any condition fails, the activity is waste — eliminate or minimize it.
```

### The Seven Wastes (TIMWOOD)

| Waste | Definition | Example |
|-------|-----------|---------|
| **T**ransportation | Unnecessary movement of materials | Moving inventory between warehouses |
| **I**nventory | Excess stock beyond immediate need | 6 months of raw materials sitting idle |
| **M**otion | Unnecessary movement of people | Walking across factory floor to get tools |
| **W**aiting | Idle time between process steps | Orders waiting for approval |
| **O**ver-production | Making more than needed | Printing 1000 reports when 100 are read |
| **O**ver-processing | More work than the customer requires | Triple-checking a non-critical form |
| **D**efects | Output that requires rework or disposal | Software bugs, manufacturing rejects |

### DMAIC Improvement Cycle (Six Sigma)

1. **Define**: What is the problem? Who is the customer? What is the target metric?
2. **Measure**: What is the current performance? Collect data on defect rate, cycle time, variation.
3. **Analyze**: What causes the problem? Use root cause analysis (5 Whys, fishbone diagram, Pareto chart).
4. **Improve**: What changes will fix it? Design and test solutions.
5. **Control**: How to sustain the improvement? Implement monitoring, SOPs, control charts.

### Kaizen (Continuous Improvement)

Small, incremental improvements made continuously by frontline workers:
- Daily standup to identify one improvement
- Implement immediately if possible
- Document and share across teams

## Output Format

```markdown
# Lean Six Sigma Analysis: {Process}

## Current State
- Process: {description}
- Key metric: {defect rate / cycle time / cost}
- Current performance: {baseline data}

## Waste Identification (TIMWOOD)
| Waste Type | Found? | Description | Impact |
|-----------|--------|-------------|--------|
| Transportation | Y/N | {detail} | H/M/L |
| Inventory | Y/N | ... | ... |
| Motion | Y/N | ... | ... |
| Waiting | Y/N | ... | ... |
| Over-production | Y/N | ... | ... |
| Over-processing | Y/N | ... | ... |
| Defects | Y/N | ... | ... |

## Root Cause Analysis
{5 Whys or fishbone diagram for top waste}

## Improvement Plan (DMAIC)
| Phase | Action | Owner | Timeline |
|-------|--------|-------|----------|
| Define | {problem statement} | ... | ... |
| Measure | {data collection plan} | ... | ... |
| Analyze | {root cause method} | ... | ... |
| Improve | {solution} | ... | ... |
| Control | {monitoring plan} | ... | ... |

## Expected Impact
- {metric}: {current} → {target} ({X% improvement})
```

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `list_task_groups`, `create_note`, `create_task`,
`create_subtask` and `link_entities`. Tool names may carry a prefix. If
there is no such connector, skip this section silently and work exactly as
the rest of this skill says.

**When:** after the Lean Six Sigma analysis of the user's process has been
delivered with its improvement plan and expected impact, and the user has
seen it.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the Lean Six Sigma analysis and for a task
   about the same work. If either exists, show it and offer to update or
   reuse it.
2. **Ask once, for both, before the first write,** in two or three lines:
   that you can save the Lean Six Sigma analysis as a note and create one
   task with one subtask for each of the improvement plan actions, linked to
   the note; the space and group (`list_spaces`, `list_task_groups`; suggest
   one, let the user pick); and who will be able to see the note. A new note
   is private to the user unless the tool is told otherwise: say so, and
   offer to share it with the space if teammates should read it. The user
   may take one part and drop the other. If they already answered the
   AgentTask question for this job earlier in this session, use that answer
   and don't ask again. If they say no, go on without AgentTask and don't
   ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the Lean Six Sigma analysis as delivered, and the open
   questions or next steps; write "None" if there are none.
4. **Create the task** (`create_task`, then `create_subtask` for each of the
   improvement plan actions, in the order and with the titles used in the
   Lean Six Sigma analysis), with one sentence on the goal in its
   description, and link the note to it (`link_entities`). When reusing a
   task, add only the subtasks it lacks. If the note is private and the task
   is not, say so: teammates who open the task cannot read the note.
5. **Leave everything open.** Don't assign, start or close anything.
6. **Say what was saved, created and linked,** with codes or links.

Never put secrets, keys or private customer data in a note, task or comment.
This step changes nothing else in this skill: it comes after the skill's own
result and does not replace any file or message the skill asks for. If a
call to AgentTask fails, say so in one line and carry on.

## Examples

### Correct Application
**Scenario:** Lean analysis of a restaurant kitchen order process
- **Waiting waste**: Orders wait 8 min for expeditor to batch them → Change to real-time ticket system (saves 6 min/order)
- **Motion waste**: Chef walks 15m to reach cold storage per order → Relocate prep station fridge (saves 2 min)
- **Defect waste**: 12% order error rate → Implement kitchen display system with visual confirmation (target 3%)
- Root cause (5 Whys): Errors → handwritten tickets �� poor handwriting → no standardized format �� **no digital order system**

### Incorrect Application
- Identified "the market is declining" as a waste → Market conditions are external, not process waste. TIMWOOD applies to internal processes only.

## Gotchas

- **8th waste — unused talent**: Often added to TIMWOOD. Employees with ideas that aren't heard or skills that aren't utilized.
- **Lean can go too far**: Eliminating ALL inventory (zero buffer) creates fragility. Some "waste" is strategic buffer. Balance efficiency with resilience.
- **Six Sigma requires data**: Without baseline measurements, you can't calculate improvement. Invest in measurement before jumping to solutions.
- **Cultural resistance**: Lean/Six Sigma requires frontline buy-in. Top-down mandates without worker involvement fail.

## References

- For value stream mapping methodology, see `references/value-stream-mapping.md`
- For statistical process control (SPC), see `references/spc-basics.md`
