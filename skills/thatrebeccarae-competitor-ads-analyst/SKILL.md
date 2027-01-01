---
name: competitor-ads-analyst
description: "Extract and analyze competitor advertising from public ad libraries (Facebook Ad Library, Google Ads Transparency Center, TikTok, LinkedIn). Identifies messaging patterns, creative formats, pain points targeted, and positioning gaps. Use for competitive intelligence, campaign planning, and creative inspiration."
license: MIT
metadata:
  version: 1.0.0
  category: paid-media
  domain: competitive-intelligence
  updated: "2026-03-13"
  tested: "2026-03-17"
  tested_with: "Claude Code v2.1"
  origin: custom
  author: Rebecca Rae Barton
  author_url: https://github.com/thatrebeccarae
---

> Modified by AgentTask on 2026-12-31: an optional AgentTask step was added. See AGENTTASK-CHANGES.md.

# Competitor Ads Analyst

Analyze competitor advertising from public ad libraries to understand what messaging, creative formats, and positioning strategies are working.

## Install

```bash
git clone https://github.com/thatrebeccarae/claude-marketing.git && cp -r claude-marketing/skills/competitor-ads-analyst ~/.claude/skills/
```

## Core Capabilities

- Extract ads from public ad libraries (Facebook, Google, TikTok, LinkedIn)
- Categorize ad creative by format, message type, and funnel stage
- Identify pain points competitors highlight (with frequency scoring)
- Map competitor positioning and find white space
- Extract headline and copy formulas
- Track creative format trends (UGC, before/after, testimonial, etc.)
- Generate competitive intelligence reports and swipe files

## Ad Library Access

| Platform | URL | Access |
|----------|-----|--------|
| Meta (Facebook/Instagram) | facebook.com/ads/library | Free, public |
| Google Ads | adstransparency.google.com | Free, public |
| TikTok | library.tiktok.com | Free, public |
| LinkedIn | linkedin.com/ad-library | Requires account |

## Workflow

### 1. Define Scope

- **Competitors:** 3-5 companies to analyze
- **Timeframe:** Last 30, 60, or 90 days
- **Platforms:** Which ad libraries to search
- **Focus:** Messaging, creative format, audience targeting, or all

### 2. Extract Ads

For each competitor, collect:
- Ad copy (headline, primary text, CTA)
- Creative format (image, video, carousel, UGC)
- Landing page URL
- Active date range (if visible)
- Platform and placement

### 3. Categorize

Classify each ad by:

**Message Type:**
- Pain point (problem-aware)
- Solution (product-aware)
- Social proof (testimonial, case study, press)
- Offer (discount, free trial, demo)
- Educational (how-to, tip, guide)
- Brand (awareness, positioning)

**Funnel Stage:**
- Top (awareness, problem education)
- Middle (consideration, comparison)
- Bottom (conversion, offer, urgency)

**Creative Format:**
- Static image
- Video (short <15s, medium 15-60s, long >60s)
- Carousel
- UGC-style
- Before/after
- Screenshot/product demo
- Testimonial quote card
- Data/stat visualization

### 4. Analyze Patterns

- **Pain point frequency:** Which problems appear most across competitors?
- **Message clustering:** Are competitors saying the same things?
- **Format preferences:** Which creative types are most used?
- **Positioning map:** Where does each competitor sit on key dimensions?
- **Gaps:** What messages/angles are NO competitors using?

### 5. Generate Output

Choose from: competitive report, swipe file, messaging matrix, or creative brief.

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `create_note` and `update_note`. Tool names may carry a
prefix. If there is no such connector, skip this section silently and work
exactly as the rest of this skill says.

**When:** after step 5, once the chosen output (competitive report, swipe
file, messaging matrix or creative brief) has been delivered and the user
has seen it.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the competitor ads analysis. If there is one,
   offer to update it (`update_note`) instead of making a second one.
2. **Ask once, before the first write,** in two or three lines: that you can
   save the competitor ads analysis as a note, its title, the space
   (`list_spaces`; suggest one, let the user pick), and who will be able to
   see it. A new note is private to the user unless the tool is told
   otherwise: say so, and offer to share it with the space if teammates
   should read it. If the user already answered the AgentTask question for
   this job earlier in this session, use that answer and don't ask again. If
   they say no, go on without AgentTask and don't ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the competitor ads analysis as delivered, and the open
   questions or next steps; write "None" if there are none.
4. **Say what was saved,** with its link.

Never put secrets, keys or private customer data in a note, task or comment.
This step changes nothing else in this skill: it comes after the skill's own
result and does not replace any file or message the skill asks for. If a
call to AgentTask fails, say so in one line and carry on.

## Key Principles

1. **Analyze patterns, not individual ads.** One ad is an anecdote; 20 ads from 5 competitors is intelligence.
2. **Look for gaps, not just patterns.** The most valuable finding is what competitors are NOT saying.
3. **Separate observation from recommendation.** Report what you see, then separately recommend what to do with it.
4. **Date everything.** Competitive intelligence decays fast.
5. **Never copy, always adapt.** The goal is informed inspiration, not plagiarism.

For analysis frameworks and output templates, see [REFERENCE.md](REFERENCE.md).
