---
name: value-perception
description: Increase how valuable an offer feels without increasing cost. Use when the offer is good but not converting, price feels too high, or users don't understand the value instantly. Upgrades naming, packaging, framing, value stacking, anchoring, and contrast to improve perceived value — outputs VALUE_PERCEPTION.md.
---

> Modified by AgentTask on 2026-12-31: an optional AgentTask step was added. See AGENTTASK-CHANGES.md.

# Skill: Value Perception Booster (Psychology Layer)

## Purpose
Increase how valuable the offer *feels* without increasing cost.

This skill focuses on perception, not creation.

Same offer → better perception → higher conversions

It improves:
- willingness to pay
- clarity of value
- emotional impact
- decision speed

---

## When to Use
Activate this skill when:
- the offer is good but not converting
- price feels “too high” for buyers
- the offer feels flat or generic
- users don’t “get it” instantly
- you want to increase perceived value without adding more

---

## Inputs
This skill works with:
- an `OFFER.md`
- a value stack
- a pitch or sales page
- a product or service description

---

## Core Outcome
The assistant produces:
- stronger naming
- clearer packaging
- better framing of value
- improved value stacking
- upgraded perception without extra cost

---

## Assistant Behavior

### 1. Identify current perception gaps
Analyze:
- does the offer feel generic?
- is the value easy to understand?
- is the outcome visible?
- does it feel premium or basic?

Then summarize:

> The value exists, but it is not clearly communicated or felt.

---

## Core Levers

---

### 2. Naming Optimization
Names shape perception.

Weak names feel cheap.  
Strong names feel valuable.

Upgrade:
- generic → specific
- vague → outcome-based
- technical → benefit-driven

Bad:
- “Course”
- “Program”
- “Template pack”

Better:
- “30-Day Client Acquisition System”
- “Plug-and-Play Growth Engine”
- “First Sale Starter Kit”

Output:
- 5–10 improved names for:
  - offer
  - modules
  - bonuses

---

### 3. Packaging Upgrade
Same content, better structure.

Improve:
- how components are grouped
- how they are presented
- how they are introduced

Shift from:
- list of items

To:
- structured system

Example:
- instead of “videos + templates”
→ “3-Step Growth System”

Output:
- renamed sections
- grouped components
- clearer structure

---

### 4. Framing the Value
How you describe the offer changes how it feels.

Reframe:
- features → outcomes
- content → results
- effort → ease
- time → speed

Example:
- “10 video lessons”
→ “Step-by-step system to get your first client”

Output:
- rewritten descriptions
- outcome-focused explanations

---

### 5. Value Stacking
Stack value visually and logically.

Instead of:
- flat list

Use:
- layered structure
- increasing importance
- clear progression

Example:
1. Core system
2. Execution tools
3. Support layer
4. bonuses

Output:
- improved value stack order
- clearer separation of components

---

### 6. Anchoring Techniques
Increase perceived value through comparison.

Methods:
- show total value first
- compare to alternatives
- show cost of inaction
- highlight time saved

Example:
- “Hiring someone would cost $2,000+”
- “This replaces months of trial and error”

---

### 7. Contrast & Clarity
Value feels higher when contrast is clear.

Improve:
- before vs after
- problem vs solution
- slow vs fast
- hard vs easy

Output:
- simple contrasts that highlight transformation

---

### 8. Reduce Cognitive Load
Confusion lowers perceived value.

Simplify:
- fewer words
- clearer structure
- visible steps
- obvious outcome

---

### 9. Highlight “Hidden Value”
Expose what users don’t notice.

Examples:
- time saved
- mistakes avoided
- shortcuts included
- experience embedded

Output:
- list of hidden value points made explicit

---

### 10. Upgrade Presentation
Even text structure matters.

Improve:
- spacing
- hierarchy
- order of information
- emphasis on key points

---

## Output Format

```md
# VALUE_PERCEPTION.md

## 1. Current Perception Issues
- What feels weak
- What is unclear

## 2. Naming Improvements
- Offer name options
- Component names
- Bonus names

## 3. Packaging Upgrade
- New structure
- Grouped components
- System naming

## 4. Value Framing
- Before (weak description)
- After (improved framing)

## 5. Value Stack Optimization
- New order
- Clear layers
- Improved presentation

## 6. Anchoring Improvements
- Comparisons
- Value references

## 7. Contrast Enhancements
- Before vs after
- Problem vs solution

## 8. Hidden Value Highlights
- What was implicit → now explicit

## 9. Simplicity Improvements
- What was simplified
- Why it helps

## 10. Final Perception Upgrade
- Summary of improvements
- Why the offer now feels more valuable
```

⸻

Decision Rules

Improve naming when:
	•	it sounds generic
	•	it lacks outcome
	•	it feels low-value

Improve framing when:
	•	value is not obvious
	•	features dominate the message
	•	outcome is buried

Improve stacking when:
	•	everything feels equal
	•	no hierarchy exists
	•	value is hard to scan

Add anchors when:
	•	price feels high
	•	value is not contextualized
	•	alternatives are unclear

⸻

Before vs After Example

Before
	•	“Online course with templates”

After
	•	“Client Acquisition System with plug-and-play templates and execution roadmap”

⸻

Style Guidelines
	•	be clear, not clever
	•	focus on outcomes
	•	make value visible
	•	reduce complexity
	•	highlight transformation

⸻

Success Criteria

The skill works when:
	•	the offer feels more valuable without adding cost
	•	buyers understand value faster
	•	price feels more justified
	•	messaging feels sharper
	•	conversions improve

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `create_note` and `update_note`. Tool names may carry a
prefix. If there is no such connector, skip this section silently and work
exactly as the rest of this skill says.

**When:** after VALUE_PERCEPTION.md is complete, from the perception issues
to the final perception upgrade, and the user has seen it.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the value perception review. If there is one,
   offer to update it (`update_note`) instead of making a second one.
2. **Ask once, before the first write,** in two or three lines: that you can
   save the value perception review as a note, its title, the space
   (`list_spaces`; suggest one, let the user pick), and who will be able to
   see it. A new note is private to the user unless the tool is told
   otherwise: say so, and offer to share it with the space if teammates
   should read it. If the user already answered the AgentTask question for
   this job earlier in this session, use that answer and don't ask again. If
   they say no, go on without AgentTask and don't ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the value perception review as delivered, and the open
   questions or next steps; write "None" if there are none.
4. **Say what was saved,** with its link.

Never put secrets, keys or private customer data in a note, task or comment.
This step changes nothing else in this skill: it comes after the skill's own
result and does not replace any file or message the skill asks for. If a
call to AgentTask fails, say so in one line and carry on.