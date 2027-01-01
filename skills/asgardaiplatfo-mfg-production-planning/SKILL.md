---
name: "mfg-production-planning"
description: "Design production plans using MPS (Master Production Schedule), MRP (Material Requirements Planning), and capacity planning. Use this skill when the user needs to schedule production, plan material procurement, balance capacity with demand, or optimize production sequencing — even if they say 'we can't keep up with orders', 'when should we order materials', 'production scheduling', or 'how do we plan for next quarter's demand'."
metadata:
  category: "WP-03 製造業"
  tags: ["manufacturing", "production-planning", "mrp", "scheduling"]
---

> Modified by AgentTask on 2026-12-31: an optional AgentTask step was added. See AGENTTASK-CHANGES.md.

# Production Planning (MPS/MRP)

## Framework

```
IRON LAW: Plan Hierarchically — Demand → MPS → MRP → Shop Floor

Production planning flows TOP-DOWN:
1. Demand forecast / customer orders → what to make, when
2. MPS → master schedule for finished goods
3. MRP → material and component requirements (what to buy, when)
4. Shop floor scheduling → which machine, which sequence

Skipping levels (going from demand forecast directly to shop floor)
creates chaos — material shortages, capacity conflicts, missed deliveries.
```

### Planning Hierarchy

| Level | Plan | Horizon | Granularity | Decides |
|-------|------|---------|-------------|---------|
| **Strategic** | S&OP (Sales & Operations Planning) | 12-18 months | Monthly, product family | Capacity investments, workforce planning |
| **Tactical** | MPS (Master Production Schedule) | 3-6 months | Weekly, end product | What to produce each week |
| **Operational** | MRP (Material Requirements Planning) | 4-12 weeks | Daily, component/material | What to order, when, how much |
| **Execution** | Shop Floor Scheduling | 1-2 weeks | Hourly, work center | Sequence, machine assignment |

### MPS Process

1. **Inputs**: Demand forecast + customer orders + current inventory + safety stock targets
2. **Logic**: For each week, calculate: Production Needed = Demand - Beginning Inventory - Scheduled Receipts + Safety Stock
3. **Output**: Planned production quantities by week for each finished product
4. **Constraint**: Must not exceed available capacity (rough-cut capacity planning check)

### MRP Process

1. **Inputs**: MPS (what to make) + BOM (Bill of Materials — what it's made of) + Inventory status + Lead times
2. **Logic**: "Explode" the BOM — for each finished good, calculate when each component/material must be ordered to arrive in time
3. **Output**: Planned purchase orders and production orders with dates and quantities
4. **Key calculation**: Order date = Need date - Lead time

### Scheduling Algorithms

| Algorithm | Rule | Best When |
|-----------|------|-----------|
| **FCFS** (First Come First Served) | Process in order received | Low complexity, fairness matters |
| **SPT** (Shortest Processing Time) | Shortest job first | Minimize average flow time |
| **EDD** (Earliest Due Date) | Most urgent due date first | Minimize late deliveries |
| **Bottleneck-first** | Schedule the constraint first, subordinate rest | Capacity-constrained environments (TOC logic) |

### SMED (Single-Minute Exchange of Die)

Reduce changeover time to increase flexibility:
1. Separate internal setup (machine stopped) from external (can do while running)
2. Convert internal to external where possible
3. Streamline remaining internal steps
4. Practice and standardize

## Output Format

```markdown
# Production Plan: {Product/Period}

## Demand vs Capacity
| Week | Demand | Available Capacity | Gap |
|------|--------|-------------------|-----|
| W1 | {units} | {units} | {+/-} |

## Master Production Schedule
| Week | Product A | Product B | Product C | Total |
|------|----------|----------|----------|-------|
| W1 | {units} | {units} | {units} | {units} |

## Material Requirements
| Material | Quantity | Order Date | Supplier | Lead Time |
|----------|---------|-----------|----------|-----------|
| {material} | {qty} | {date} | {supplier} | {days} |

## Scheduling
| Work Center | Mon | Tue | Wed | Thu | Fri |
|------------|-----|-----|-----|-----|-----|
| {center} | {job} | {job} | ... | ... | ... |
```

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `create_note` and `update_note`. Tool names may carry a
prefix. If there is no such connector, skip this section silently and work
exactly as the rest of this skill says.

**When:** after the production plan for the product or period has been
delivered with its capacity check, master schedule and material
requirements, and the user has seen it. The note is a copy for reference and
does not replace the user's planning or ERP system.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the production plan. If there is one, offer to
   update it (`update_note`) instead of making a second one.
2. **Ask once, before the first write,** in two or three lines: that you can
   save the production plan as a note, its title, the space (`list_spaces`;
   suggest one, let the user pick), and who will be able to see it. A new
   note is private to the user unless the tool is told otherwise: say so,
   and offer to share it with the space if teammates should read it. If the
   user already answered the AgentTask question for this job earlier in this
   session, use that answer and don't ask again. If they say no, go on
   without AgentTask and don't ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the production plan as delivered, and the open
   questions or next steps; write "None" if there are none.
4. **Say what was saved,** with its link.

Never put secrets, keys or private customer data in a note, task or comment.
This step changes nothing else in this skill: it comes after the skill's own
result and does not replace any file or message the skill asks for. If a
call to AgentTask fails, say so in one line and carry on.

## Gotchas

- **Forecast accuracy limits everything**: MPS/MRP is only as good as the demand forecast. Track forecast accuracy (MAPE) and build safety stock proportional to forecast error.
- **Lead time variability kills plans**: If supplier lead time is "2-6 weeks" (4 week variability), you need safety stock for the worst case. Reduce variability through supplier management.
- **BOM accuracy is critical for MRP**: A wrong BOM means ordering wrong materials. Audit BOMs quarterly.
- **Frozen zone**: The first 1-2 weeks of MPS should be "frozen" (no changes) to allow stable execution. Changes inside the frozen zone cascade chaos through the system.
- **Finite vs infinite capacity**: Basic MRP assumes infinite capacity (ignores machine constraints). Always layer a capacity check (rough-cut or detailed) on top of MRP output.

## References

- For S&OP process design, see `references/sop-process.md`
- For demand forecasting methods, see `references/demand-forecasting.md`
