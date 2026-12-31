---
name: "marketing-skills"
description: "Use when looking for which of the 50 marketing skills fits a task. Lists them by pod and routes to one; does no marketing work itself."
license: MIT
metadata:
  version: 2.10.3
  author: Alireza Rezvani
  tags:
    - marketing
    - router
    - index
  agents:
    - claude-code
    - codex-cli
    - openclaw
---

> Modified by AgentTask on 2026-12-31: removed a paid transcript service mentioned in one skill; the marketing skills it points to are now included. See AGENTTASK-CHANGES.md.

# Marketing Skills — Directory + Router

This is the index skill for the marketing plugin. It does one job: route you to the right specialist skill, then get out of the way. For request-by-request routing logic, [shared/marketing-ops/SKILL.md](shared/marketing-ops/SKILL.md) is the canonical router — this file is the map.

**What is in this folder:** 50 specialist skills in `shared/`. Most of their Python tools use only the standard library.

## Start Here

1. **First run ever?** Use `shared/marketing-context/` to create `.claude/product-marketing-context.md`. Every other skill reads it for brand voice, personas, and competitive landscape.
2. **Know your task?** Find it in the route table below and load only that skill's `SKILL.md`.
3. **Ambiguous request?** Load `shared/marketing-ops/` — its routing matrix maps phrasings to skills.

## Route Table

All paths are relative to this folder (`${CLAUDE_SKILL_DIR}`).

### Foundation + Ops
| Task | Skill |
|---|---|
| Capture brand/product context (run first) | `shared/marketing-context/` |
| Route a request, plan campaigns, pick channels | `shared/marketing-ops/` |
| Demand gen programs, funnel + CRM ops | `shared/marketing-demand-acquisition/` |
| Positioning, ICP, product marketing strategy | `shared/marketing-strategy-pmm/` |
| Brand voice/visual consistency audits | `shared/brand-guidelines/` |

### Content
| Task | Skill |
|---|---|
| Write blog posts, articles, guides | `shared/content-production/` |
| Plan what content to create | `shared/content-strategy/` |
| Edit copy (Seven Sweeps) | `shared/copy-editing/` |
| Fix AI-sounding content | `shared/content-humanizer/` |
| Landing/sales page copy | `shared/copywriting/` |
| Headlines, hooks, idea generation | `shared/marketing-ideas/` |
| Persuasion frameworks, mental models | `shared/marketing-psychology/` |

### SEO + AEO
| Task | Skill |
|---|---|
| Traditional SEO audit | `shared/seo-audit/` |
| AI search citations (ChatGPT, Perplexity, AI Overviews) | `shared/aeo/` |
| Programmatic SEO at scale | `shared/programmatic-seo/` |
| Structured data / schema.org | `shared/schema-markup/` |
| Site structure, internal linking | `shared/site-architecture/` |

### CRO (conversion)
| Task | Skill |
|---|---|
| Landing/marketing page conversion | `shared/page-cro/` |
| Forms | `shared/form-cro/` |
| Signup flow | `shared/signup-flow-cro/` |
| Onboarding/activation | `shared/onboarding-cro/` |
| Popups/modals | `shared/popup-cro/` |
| Paywall/upgrade screens | `shared/paywall-upgrade-cro/` |
| A/B test design + sample size | `shared/ab-test-setup/` |

### Channels
| Task | Skill |
|---|---|
| Email sequences/drips | `shared/email-sequence/` |
| Cold outbound email | `shared/cold-email/` |
| Paid ads (Google/Meta/LinkedIn) | `shared/paid-ads/` |
| Ad creative + copy | `shared/ad-creative/` |
| Social calendar + management | `shared/social-media-manager/` |
| Platform-native social posts | `shared/social-content/` |
| X/Twitter growth | `shared/x-twitter-growth/` |
| YouTube (data + strategy) | `shared/youtube-full/` |
| Video content strategy | `shared/video-content-strategist/` |
| Webinars (funnel math) | `shared/webinar-marketing/` |
| App Store / Play Store (ASO) | `shared/app-store-optimization/` |

### Growth
| Task | Skill |
|---|---|
| Launches (PH, HN, etc.) | `shared/launch-strategy/` |
| Pricing + packaging | `shared/pricing-strategy/` |
| Referral programs | `shared/referral-program/` |
| Free tools as acquisition | `shared/free-tool-strategy/` |
| Churn prevention | `shared/churn-prevention/` |

### Intelligence + Sales Enablement
| Task | Skill |
|---|---|
| Campaign performance, attribution | `shared/campaign-analytics/` |
| Tracking plans, UTM, GA4 key events | `shared/analytics-tracking/` |
| Social account analysis | `shared/social-media-analyzer/` |
| Competitor/alternatives pages | `shared/competitor-alternatives/` |
| LLM prompt templates + governance for marketing teams | `shared/prompt-engineer-toolkit/` |

### Also included
| Task | Skill |
|---|---|
| Decide what AI may do alone in marketing work | `shared/ai-decision-authority/` |
| Check business name candidates | `shared/business-name-fit/` |
| Prompts for video shots | `shared/cinematic-shot-prompting/` |
| Local SEO | `shared/local-seo-manager/` |
| Audit sources behind claims | `shared/source-audit/` |

## Python Tools

Each skill documents its own tools in its SKILL.md (a "Tools" or workflow section with exact CLI lines). Invoke from the skill's folder:

```bash
python3 "${CLAUDE_SKILL_DIR}"/shared/<skill>/scripts/<tool>.py --help
```

Most scripts run a demo with no args.

## Rules

- Load ONE specialist skill per task — never bulk-load.
- If `.claude/product-marketing-context.md` exists, read it before any marketing task.
- `content-creator` is deprecated and not included — use `shared/content-production/`.
- Don't pip-install anything for these tools.
