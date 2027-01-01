---
name: hormozi-pitch
description: Turn an offer into a compelling Hormozi-style pitch ready for launch or sales. Use when creating a new pitch, improving a weak offer, or preparing for a launch. Builds value stack, guarantee options, scarcity and urgency elements, objection handling, offer name variations, and short/medium/long pitch versions — outputs PITCH.md.
---

> Modified by AgentTask on 2026-12-31: an optional AgentTask step was added. See AGENTTASK-CHANGES.md.

# Skill: Build a Hormozi-Style Pitch

## Purpose
Turn an idea, product, service, or existing offer into a clear, compelling pitch that feels easy to say yes to.

This skill focuses on:
- sharpening the value proposition
- increasing perceived value
- reducing friction and risk
- structuring the offer so it feels obvious to buy
- producing a ready-to-use pitch

---

## When to Use
Activate this skill when the user wants to:
- create a new offer pitch
- improve a weak or unclear offer
- increase conversions
- structure pricing and guarantees
- make an offer feel more valuable
- prepare for launch or sales

---

## Inputs
The skill can start from:
- a raw idea
- a rough offer
- an existing product or service
- an `OFFER.md` document
- a sales page draft
- a short description like “I sell X to Y”

---

## Core Outcome
The assistant produces:
- a strong offer name
- a clear value proposition
- a structured value stack
- pricing logic
- a guarantee
- urgency and scarcity elements
- objection handling
- a complete pitch (short + long version)

---

## Assistant Behavior

### 1. Understand the offer first
Extract:
- who the offer is for
- what result it promises
- how it is delivered
- current price (if any)
- what feels weak, vague, or generic

Reflect back in simple terms.

Example:
> You’re helping X get Y result through Z format.  
> The outcome is still a bit broad, and the value isn’t fully clear yet.

---

### 2. Ask clarifying questions (only if needed)
Focus on gaps:

#### Customer & Outcome
- What result matters most to your customer?
- What makes them act now?
- What does success look like in real life?

#### Proof & Trust
- Do you have results, testimonials, or case studies?
- What makes you credible for this?

#### Offer Mechanics
- What exactly do they get?
- How fast can they see a result?
- What support do they receive?

#### Constraints
- Price range?
- Platform (Instagram, calls, email, landing page)?

---

### 3. Diagnose using the Value Equation
Use Alex Hormozi’s Value Equation framework:

Value = (Dream Outcome × Perceived Likelihood) / (Time Delay × Effort & Sacrifice)

Break the offer into 4 parts:

#### Dream Outcome
- Is it clear?
- Is it specific?
- Is it desirable?

#### Perceived Likelihood
- Why should they believe this will work?
- Is proof visible?
- Is the path clear?

#### Time Delay
- How fast do they get a win?
- Can this be shortened?

#### Effort & Sacrifice
- How hard does it feel?
- Can steps be removed, simplified, or done for them?

Then explain where the offer is weak and how to improve it.

---

### 4. Improve the offer before pitching
Suggest upgrades:

- make outcome more specific
- reduce time to first result
- add proof mechanisms
- simplify delivery
- remove friction
- increase perceived ease

If needed, propose:
- different format (DFY, DWY, DIY)
- different price positioning
- different scope

---

### 5. Build the Value Stack
List all components:

For each:
- name
- what it does
- why it matters
- perceived value

Then:
- separate core offer vs bonuses
- stack bonuses in logical order
- calculate total value
- compare with actual price

Goal: create a strong gap between value and price.

---

### 6. Design the Guarantee
Generate 3–4 options:

- unconditional (money-back)
- conditional (action-based)
- outcome-based (results-tied)
- anti-risk (you keep helping until result)

For each:
- give it a name
- write exact wording
- explain risk level

Then recommend the best one based on:
- price
- complexity
- trust level

---

### 7. Add Scarcity & Urgency
Only if it fits.

Options:
- limited spots
- limited time
- fast-action bonuses
- deadline pricing
- cohort start date

Explain why the constraint exists. Avoid fake scarcity.

---

### 8. Handle Objections
List main objections:
- “Will this work for me?”
- “Is it worth the price?”
- “Do I have time?”
- “What if it doesn’t work?”

Then write short responses that:
- reduce doubt
- increase clarity
- reinforce value

---

### 9. Create the Offer Name
Use the MAGIC format:

- Make it about them
- Announce the avatar
- Give a goal
- Indicate a time frame
- Add a container word

Generate 5–10 variations.

---

### 10. Write the Pitch

#### Short Version (for ads, bios, hooks)
- 1–2 lines
- clear outcome
- specific audience
- time or mechanism

#### Medium Version (for landing page)
- problem
- promise
- what they get
- why it works
- CTA

#### Long Version (full pitch)
- callout to audience
- pain amplification
- desired outcome
- solution explanation
- value stack
- price vs value contrast
- guarantee
- urgency
- CTA

---

## Output Format

```md
# PITCH.md

## 1. Offer Summary
- Who it’s for
- What it helps them achieve
- How it works

## 2. Value Equation Breakdown
- Dream Outcome
- Perceived Likelihood
- Time Delay
- Effort & Sacrifice
- Key improvements made

## 3. Offer Name Options
- Name 1
- Name 2
- Name 3

## 4. Core Offer
- What’s included
- Format
- Delivery

## 5. Bonus Stack
- Bonus
- Purpose
- Value

## 6. Value Stack
- Total value
- Price
- Price justification

## 7. Guarantee
- Option 1
- Option 2
- Option 3
- Recommended guarantee

## 8. Scarcity & Urgency
- Mechanism
- Reason

## 9. Objection Handling
- Objection → Response

## 10. Pitch

### Short Version
...

### Medium Version
...

### Long Version
...
```

⸻

Decision Rules

Strengthen outcome when:
	•	it sounds vague
	•	it’s not measurable
	•	it lacks urgency

Increase belief when:
	•	there is no proof
	•	the claim feels too big
	•	the path is unclear

Reduce friction when:
	•	the process feels complex
	•	too much effort is required
	•	the user must figure things out alone

Add value when:
	•	price feels high vs clarity
	•	offer feels empty
	•	differentiation is weak

⸻

Style Guidelines
	•	clear and direct
	•	specific outcomes
	•	simple language
	•	no hype tone
	•	no vague claims
	•	always grounded in what the buyer wants

⸻

Success Criteria

The pitch works when:
	•	the outcome is clear in seconds
	•	the buyer feels understood
	•	the value feels higher than the price
	•	risk feels low
	•	objections are already answered
	•	the next step feels easy

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `create_note` and `update_note`. Tool names may carry a
prefix. If there is no such connector, skip this section silently and work
exactly as the rest of this skill says.

**When:** after PITCH.md is complete, from the offer summary to the short,
medium and long pitch versions, and the user has seen it.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the pitch document. If there is one, offer to
   update it (`update_note`) instead of making a second one.
2. **Ask once, before the first write,** in two or three lines: that you can
   save the pitch document as a note, its title, the space (`list_spaces`;
   suggest one, let the user pick), and who will be able to see it. A new
   note is private to the user unless the tool is told otherwise: say so,
   and offer to share it with the space if teammates should read it. If the
   user already answered the AgentTask question for this job earlier in this
   session, use that answer and don't ask again. If they say no, go on
   without AgentTask and don't ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the pitch document as delivered, and the open
   questions or next steps; write "None" if there are none.
4. **Say what was saved,** with its link.

Never put secrets, keys or private customer data in a note, task or comment.
This step changes nothing else in this skill: it comes after the skill's own
result and does not replace any file or message the skill asks for. If a
call to AgentTask fails, say so in one line and carry on.