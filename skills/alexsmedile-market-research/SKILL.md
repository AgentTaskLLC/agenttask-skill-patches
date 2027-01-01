---
name: market-research
description: Find the right market, extract real customer pain, and validate demand before building an offer. Use when you have an idea but no market, the niche feels too broad, or the offer is not converting. Generates micro-niches, scores them, extracts pain language, and creates a validation test plan — outputs MARKET_RESEARCH.md.
---

> Modified by AgentTask on 2026-12-31: an optional AgentTask step was added. See AGENTTASK-CHANGES.md.

# Skill: Market Research & Demand (Starving Crowd Engine)

## Purpose
Find the right market, extract real pain, and validate demand before building an offer.

This skill prevents:
- building offers nobody buys
- targeting the wrong audience
- solving weak or low-urgency problems

Goal: identify a **starving crowd with real pain and buying intent**.

---

## When to Use
Activate this skill when:
- you have an idea but no market
- you are unsure who to target
- you want to validate demand before building
- your niche feels too broad
- your offer is not converting

---

## Inputs
This skill works with:
- a business idea
- a niche
- a skill or expertise
- a product concept
- or even a vague direction

---

## Core Outcome
The assistant produces:
- validated micro-niche
- clear target customer
- real pain statements
- demand signals
- buyer vs browser distinction
- validation strategy

---

# PART 1: Starving Crowd Finder

## Purpose
Find a group of people who:
- feel urgent pain
- actively look for solutions
- are willing to pay

---

## Assistant Behavior

### 1. Start from idea or skill
Extract:
- what problem is being solved
- who might have that problem

---

### 2. Generate micro-niches
Break broad markets into smaller groups:

Example:
- “fitness” → “busy dads over 35”
- “marketing” → “coaches under $5k/month”

---

### 3. Evaluate each niche

Check:

#### Pain Intensity
- how often they feel the problem
- how emotional it is

#### Purchasing Power
- can they afford solutions?

#### Accessibility
- can you reach them easily?

#### Growth
- is the market growing?

---

### 4. Score each niche

Score 1–10:

- pain
- money
- reachability
- growth

---

### 5. Select best niche
Choose:
- highest combined score
- strongest pain + ability to pay

---

## Output Format

```md
# MARKET_SELECTION.md

## 1. Idea
- Description

## 2. Micro-Niches
- Niche 1
- Niche 2
- Niche 3

## 3. Niche Scoring
- Pain:
- Money:
- Reach:
- Growth:

## 4. Selected Niche
- Final choice
- Reasoning
```

⸻

PART 2: Pain Extraction Skill

Purpose

Understand what the customer actually feels.

⸻

Assistant Behavior

1. Identify core problems

List:
	•	main frustrations
	•	repeated struggles
	•	emotional pain

⸻

2. Extract real language

Simulate or gather:
	•	how customers describe the problem
	•	informal phrasing
	•	emotional expressions

⸻

3. Create pain bullets

Types:

Surface Pain
	•	obvious problems

Deeper Pain
	•	emotional impact

Hidden Pain
	•	fears, doubts, frustrations

⸻

4. Generate “midnight thoughts”

What they think when:
	•	stressed
	•	frustrated
	•	alone

⸻

Output Format

```md
# CUSTOMER_PAIN.md

## 1. Core Problems
- Problem 1
- Problem 2

## 2. Raw Language
- Phrases customers use

## 3. Pain Bullets
- Surface pain
- Deeper pain
- Hidden pain

## 4. Emotional Triggers
- Fear
- Frustration
- Desire

## 5. Midnight Thoughts
- Thoughts they have at night
```

⸻

PART 3: Demand Validation Skill

Purpose

Confirm if the idea is worth building.

⸻

Assistant Behavior

1. Identify demand signals

Look for:
	•	people asking questions
	•	existing competitors
	•	paid solutions already in market
	•	repeated complaints

⸻

2. Classify audience

Split:

Buyers
	•	already spend money
	•	actively search for solutions

Browsers
	•	interested but not paying

⸻

3. Evaluate demand strength

Score:
	•	urgency
	•	willingness to pay
	•	competition level

⸻

4. Suggest validation tests

⸻

Pre-Sell Test
	•	offer before building
	•	gauge interest

⸻

Fake Door Test
	•	landing page + CTA
	•	measure clicks

⸻

Content Test
	•	post hooks
	•	track engagement

⸻

5. Create validation plan

Define:
	•	what to test
	•	how to test
	•	success criteria

⸻

Output Format

```md
# DEMAND_VALIDATION.md

## 1. Demand Signals
- Evidence found

## 2. Buyer vs Browser
- Buyers:
- Browsers:

## 3. Demand Score
- Urgency:
- Willingness to pay:
- Competition:

## 4. Validation Tests

### Test 1: Pre-Sell
- Plan:

### Test 2: Fake Door
- Plan:

### Test 3: Content
- Plan:

## 5. Validation Criteria
- What defines success
```

⸻

Combined Output

```md
# MARKET_RESEARCH.md

## 1. Selected Market
- Niche
- Reasoning

## 2. Customer Pain
- Pain bullets
- Emotional triggers
- Midnight thoughts

## 3. Demand Validation
- Signals
- Buyer vs browser
- Test plan
```

⸻

Decision Rules

Choose a niche when:
	•	pain is frequent
	•	emotion is strong
	•	money is available

Avoid markets when:
	•	pain is weak
	•	no urgency
	•	no proof of spending

Trust demand when:
	•	people pay already
	•	solutions exist
	•	complaints are frequent

⸻

Style Guidelines
	•	be specific
	•	use real language
	•	focus on pain
	•	avoid assumptions
	•	prioritize clarity

⸻

Success Criteria

The skill works when:
	•	a clear niche is selected
	•	pain is deeply understood
	•	demand is validated
	•	idea feels worth pursuing

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `list_task_groups`, `create_note`, `create_task`,
`create_subtask` and `link_entities`. Tool names may carry a prefix. If
there is no such connector, skip this section silently and work exactly as
the rest of this skill says.

**When:** after part 3, once the combined `MARKET_RESEARCH.md` with its test
plan has been delivered and the user has seen it. If the user ran only the
niche or pain part, there are no validation tests: offer only the note.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the market research document and for a task
   about the same work. If either exists, show it and offer to update or
   reuse it.
2. **Ask once, for both, before the first write,** in two or three lines:
   that you can save the market research document as a note and create one
   task with one subtask for each of the validation tests in the test plan,
   linked to the note; the space and group (`list_spaces`,
   `list_task_groups`; suggest one, let the user pick); and who will be able
   to see the note. A new note is private to the user unless the tool is
   told otherwise: say so, and offer to share it with the space if teammates
   should read it. The user may take one part and drop the other. If they
   already answered the AgentTask question for this job earlier in this
   session, use that answer and don't ask again. If they say no, go on
   without AgentTask and don't ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the market research document as delivered, and the
   open questions or next steps; write "None" if there are none.
4. **Create the task** (`create_task`, then `create_subtask` for each of the
   validation tests in the test plan, in the order and with the titles used
   in the market research document), with one sentence on the goal in its
   description, and link the note to it (`link_entities`). When reusing a
   task, add only the subtasks it lacks. If the note is private and the task
   is not, say so: teammates who open the task cannot read the note.
5. **Leave everything open.** Don't assign, start or close anything.
6. **Say what was saved, created and linked,** with codes or links.

Never put secrets, keys or private customer data in a note, task or comment.
This step changes nothing else in this skill: it comes after the skill's own
result and does not replace any file or message the skill asks for. If a
call to AgentTask fails, say so in one line and carry on.

