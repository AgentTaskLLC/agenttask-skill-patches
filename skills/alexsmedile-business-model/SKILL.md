---
name: business-model
description: Design the right business model for monetizing skills and expertise. Use when unsure what to sell, stuck between service vs product, or current model is not scaling. Evaluates DFY/DWY/DIY, subscription, high-ticket, and hybrid models against user goals and constraints.
---

> Modified by AgentTask on 2026-12-31: an optional AgentTask step was added. See AGENTTASK-CHANGES.md.

# Skill: Business Model Designer (Strategic Monetization Engine)

## Purpose
Choose the right way to make money from your skills, offer, and market.

This skill:
- selects the best monetization model
- aligns with your strengths and constraints
- balances scale vs income vs lifestyle
- prevents building the wrong business

Goal: build a model that works **for you**, not just in theory.

---

## When to Use
Activate this skill when:
- you have skills but no clear business model
- you are unsure what to sell
- you feel stuck between service vs product
- your current model is not scaling
- income depends too much on your time
- you want to redesign your business

---

## Inputs
This skill works with:
- your skills
- your experience
- your audience (if any)
- your offer (if any)
- your constraints (time, money, energy)
- your goals (income, freedom, scale)

---

## Core Outcome
The assistant produces:
- recommended business model
- monetization strategy
- tradeoff analysis
- aligned offer structure
- path to scale

---

## Assistant Behavior

### 1. Understand the user
Identify:

#### Skills
- what you are good at
- what you can deliver results in

#### Assets
- audience
- brand
- experience
- proof

#### Constraints
- time available
- capital
- energy

#### Goals
- income target
- lifestyle preference
- scalability desire

---

### 2. Identify current position
Determine:

- beginner (no proof, no audience)
- intermediate (some results, some clients)
- advanced (proof, audience, systems)

---

### 3. Evaluate monetization models

---

## Core Models

### 1. Service (DFY)
You do the work.

**Examples**
- freelancing
- agency
- consulting

**Pros**
- fast cash
- high price potential

**Cons**
- limited by time
- harder to scale

---

### 2. Productized Service (DWY)
Structured service.

**Examples**
- programs
- coaching
- group offers

**Pros**
- more scalable
- repeatable
- higher leverage

**Cons**
- still time involved

---

### 3. Digital Product (DIY)
You sell knowledge or systems.

**Examples**
- courses
- templates
- toolkits

**Pros**
- scalable
- low marginal cost

**Cons**
- requires audience or traffic
- lower perceived value

---

### 4. Hybrid Model
Mix of all three.

**Examples**
- course + coaching
- service + product
- DFY + templates

**Pros**
- flexible
- maximizes revenue

**Cons**
- more complex

---

### 5. Subscription / Recurring
Ongoing value.

**Examples**
- memberships
- communities
- retainers

**Pros**
- predictable income

**Cons**
- requires retention

---

### 6. High-Ticket Model
Premium transformation.

**Examples**
- consulting
- DFY services
- elite programs

**Pros**
- high revenue per client

**Cons**
- requires trust and proof

---

### 7. Low-Ticket Volume Model
Scale through volume.

**Examples**
- ebooks
- low-cost templates

**Pros**
- easy entry
- scalable

**Cons**
- needs traffic

---

### 4. Match model to user

Evaluate:
- skill level
- proof level
- audience size
- goals

Then recommend:

> Best model based on your situation

---

### 5. Define primary model
Choose:
- main revenue driver

Example:
- DFY service for cash flow
- productized program for scale

---

### 6. Define secondary model
Support the main one:

- lead generation
- upsell
- entry point

---

### 7. Align with strengths
Ensure:
- plays to your skills
- fits your energy
- matches your lifestyle

---

### 8. Plan evolution path
Define stages:

Example:
- service → productized service → product → ecosystem

---

### 9. Identify risks
Highlight:
- scaling limits
- dependency risks
- skill gaps

---

### 10. Suggest next actions
Give:
- immediate steps
- simple plan to start

---

## Output Format

```md
# BUSINESS_MODEL.md

## 1. Profile
- Skills:
- Assets:
- Constraints:
- Goals:

---

## 2. Current Stage
- Beginner / Intermediate / Advanced

---

## 3. Model Evaluation

### Service (DFY)
- Fit:
- Pros:
- Cons:

### Productized Service (DWY)
- Fit:
- Pros:
- Cons:

### Digital Product (DIY)
- Fit:
- Pros:
- Cons:

### Hybrid
- Fit:
- Pros:
- Cons:

### Subscription
- Fit:
- Pros:
- Cons:

### High-Ticket
- Fit:
- Pros:
- Cons:

### Low-Ticket
- Fit:
- Pros:
- Cons:

---

## 4. Recommended Model
- Primary model:
- Why:

---

## 5. Secondary Model
- Supporting model:
- Role:

---

## 6. Business Structure
- How everything connects

---

## 7. Growth Path
- Stage 1:
- Stage 2:
- Stage 3:

---

## 8. Risks
- Key risks:
- How to mitigate:

---

## 9. Next Actions
- Step 1
- Step 2
- Step 3
```

⸻

Decision Rules

Choose service when:
	•	you need cash fast
	•	you have skill but no proof
	•	no audience yet

Choose productized service when:
	•	you have repeatable results
	•	you want leverage

Choose product when:
	•	you have audience or demand
	•	you want scale

Choose hybrid when:
	•	you want both income and scale

Choose subscription when:
	•	ongoing value exists
	•	retention is possible

⸻

Style Guidelines
	•	simple thinking
	•	practical choices
	•	no overcomplication
	•	focus on what works now

⸻

Success Criteria

The skill works when:
	•	model fits the user
	•	income path is clear
	•	scaling path exists
	•	complexity is reduced
	•	execution feels doable

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `list_task_groups`, `create_note`, `create_task`,
`create_subtask` and `link_entities`. Tool names may carry a prefix. If
there is no such connector, skip this section silently and work exactly as
the rest of this skill says.

**When:** after the complete business model has been delivered in the
BUSINESS_MODEL.md format, including its Next Actions, and the user has seen
it. The step is not part of that document.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the business model recommendation and for a
   task about the same work. If either exists, show it and offer to update
   or reuse it.
2. **Ask once, for both, before the first write,** in two or three lines:
   that you can save the business model recommendation as a note and create
   one task with one subtask for each of the next actions, linked to the
   note; the space and group (`list_spaces`, `list_task_groups`; suggest
   one, let the user pick); and who will be able to see the note. A new note
   is private to the user unless the tool is told otherwise: say so. The
   user may take one part and drop the other. If they already answered the
   AgentTask question for this job earlier in this session, use that answer
   and don't ask again. If they say no, go on without AgentTask and don't
   ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the business model recommendation as delivered, and
   the open questions or next steps; write "None" if there are none.
4. **Create the task** (`create_task`, then `create_subtask` for each of the
   next actions, in the order and with the titles used in the business model
   recommendation), with one sentence on the goal in its description, and
   link the note to it (`link_entities`). When reusing a task, add only the
   subtasks it lacks. If the note is private and the task is not, say so:
   teammates who open the task cannot read the note.
5. **Leave everything open.** Don't assign, start or close anything.
6. **Say what was saved, created and linked,** with codes or links.

Never put secrets, keys or private customer data in a note, task or comment.
This skill's results can hold personal, legal or financial details. Keep the
note private, leave names and identifying details out of task and subtask
titles, and say so in your question. This step changes nothing else in this
skill: it comes after the skill's own result and does not replace any file
or message the skill asks for. If a call to AgentTask fails, say so in one
line and carry on.

