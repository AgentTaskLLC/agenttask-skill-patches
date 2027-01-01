---
name: customer-journey-mapping
description: Map customer journeys from awareness to advocacy. Visualize touchpoints, identify drop-off points, analyze channel interactions, and optimize the end-to-end experience. Use when the user asks about customer journey, funnel mapping, touchpoint analysis, or experience optimization.
license: MIT
metadata:
  version: 1.0.0
  category: strategy
  domain: customer-experience
  updated: "2026-03-18"
  tested: "2026-03-18"
  tested_with: "Claude Code v2.1"
  origin: custom
  author: Rebecca Rae Barton
  author_url: https://github.com/thatrebeccarae
---

> Modified by AgentTask on 2026-12-31: an optional AgentTask step was added. See AGENTTASK-CHANGES.md.

# Customer Journey Mapping

Map, analyze, and optimize the full customer journey from first touch to advocacy.

## Install

```bash
git clone https://github.com/thatrebeccarae/claude-marketing.git && cp -r claude-marketing/skills/customer-journey-mapping ~/.claude/skills/
```

## Journey Stages

| Stage | Customer Goal | Key Channels | Metrics |
|-------|-------------|-------------|---------|
| **Awareness** | Discover a solution exists | SEO, social, ads, PR, referral | Impressions, reach, brand searches |
| **Consideration** | Evaluate options | Blog, reviews, comparison, webinar | Time on site, pages/session, content downloads |
| **Decision** | Choose and purchase | Pricing page, demo, trial, sales | Conversion rate, CAC, time to close |
| **Onboarding** | Get initial value | Welcome email, docs, setup wizard | Activation rate, time to value, support tickets |
| **Retention** | Continue getting value | Product, email, success team | NRR, usage frequency, NPS |
| **Advocacy** | Recommend to others | Referral, review, community | NPS, referral rate, review count |

## Journey Map Template

For each stage, document:

```markdown
### [Stage Name]

**Customer goal:** What are they trying to accomplish?
**Emotional state:** How do they feel? (confident, anxious, frustrated, delighted)
**Touchpoints:**
- [Channel 1]: [Specific interaction]
- [Channel 2]: [Specific interaction]

**Pain points:**
- [What causes friction or frustration]

**Opportunities:**
- [How to improve the experience]

**Key metric:** [Primary measurement]
**Drop-off risk:** [What causes people to leave at this stage]
```

## Touchpoint Inventory

### Common B2B SaaS Touchpoints

| Stage | Touchpoint | Owner |
|-------|-----------|-------|
| Awareness | Google search result | SEO/Content |
| Awareness | LinkedIn ad | Paid Media |
| Awareness | Blog post | Content |
| Consideration | Product page | Marketing |
| Consideration | Case study | Marketing |
| Consideration | Demo request form | Marketing |
| Decision | Sales demo | Sales |
| Decision | Pricing page | Product/Marketing |
| Decision | Proposal/contract | Sales |
| Onboarding | Welcome email sequence | CRM/CS |
| Onboarding | Setup wizard | Product |
| Onboarding | First value moment | Product |
| Retention | Feature adoption email | Product/CRM |
| Retention | QBR/check-in | CS |
| Retention | Product updates | Product |
| Advocacy | NPS survey | CS |
| Advocacy | Referral program | Growth |
| Advocacy | Case study request | Marketing |

## Drop-Off Analysis

### Identifying Drop-Offs

1. **Quantitative:** GA4 funnel reports, cohort analysis, conversion tracking
2. **Qualitative:** Session recordings, user interviews, support ticket themes
3. **Survey:** Post-interaction surveys at each stage transition

### Common Drop-Off Points

| Transition | Drop-Off Cause | Fix |
|-----------|---------------|-----|
| Awareness → Consideration | Irrelevant content, slow site | Better targeting, speed optimization |
| Consideration → Decision | No social proof, unclear pricing | Add reviews, transparent pricing |
| Decision → Onboarding | Complex signup, payment friction | Simplify form, offer trial |
| Onboarding → Retention | No clear first value, poor UX | Guided setup, time-to-value focus |
| Retention → Advocacy | No program, not asked | Referral program, NPS follow-up |

## Persona-Based Journeys

Different personas take different paths. Create journey variants for:
- **By role:** Technical evaluator vs executive buyer vs end user
- **By company size:** SMB (self-serve) vs enterprise (sales-assisted)
- **By intent:** Problem-aware vs solution-aware vs product-aware
- **By channel:** Inbound (SEO/content) vs outbound (sales/ads)

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `create_note` and `update_note`. Tool names may carry a
prefix. If there is no such connector, skip this section silently and work
exactly as the rest of this skill says.

**When:** once the journey map has been delivered with its stages,
touchpoints, pain points, opportunities and drop-off risks, including any
persona variants the user asked for. Skip it for general questions about
journeys that give no map.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the customer journey map. If there is one,
   offer to update it (`update_note`) instead of making a second one.
2. **Ask once, before the first write,** in two or three lines: that you can
   save the customer journey map as a note, its title, the space
   (`list_spaces`; suggest one, let the user pick), and who will be able to
   see it. A new note is private to the user unless the tool is told
   otherwise: say so, and offer to share it with the space if teammates
   should read it. If the user already answered the AgentTask question for
   this job earlier in this session, use that answer and don't ask again. If
   they say no, go on without AgentTask and don't ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the customer journey map as delivered, and the open
   questions or next steps; write "None" if there are none.
4. **Say what was saved,** with its link.

Never put secrets, keys or private customer data in a note, task or comment.
This step changes nothing else in this skill: it comes after the skill's own
result and does not replace any file or message the skill asks for. If a
call to AgentTask fails, say so in one line and carry on.

## Integration with Other Skills

- **google-analytics** — Pull funnel data and conversion paths
- **cro-auditor** — Deep-dive on high-drop-off pages
- **retention-churn-prevention** — Retention and advocacy stage optimization
- **icp-research** — Define personas for journey variants
