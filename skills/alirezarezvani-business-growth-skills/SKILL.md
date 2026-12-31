---
name: "business-growth-skills"
description: "Use when a growth request needs routing between customer-success-manager, sales-engineer, revenue-operations, contract-and-proposal-writer and support-ops."
license: MIT
metadata:
  version: 2.9.0
  author: Alireza Rezvani
  tags:
    - business
    - customer-success
    - sales
    - revenue-operations
    - growth
  agents:
    - claude-code
    - codex-cli
    - openclaw
---

> Modified by AgentTask on 2026-12-31: nothing removed; the five skills it points to are now included in this folder. See AGENTTASK-CHANGES.md.

# Business & Growth Skills — Router

This folder bundles **5 skills** under `shared/`. Each skill is self-contained.

## Routing table

Match the request, then load `${CLAUDE_SKILL_DIR}/shared/<skill>/SKILL.md` (`${CLAUDE_SKILL_DIR}` is the folder this file is in). If multiple rows match, ask one clarifying question first.

| Request signals | Skill | Path |
|---|---|---|
| Customer health scores, churn risk, expansion plays | customer-success-manager | `shared/customer-success-manager/` |
| RFP/RFI coverage, competitive positioning, PoC plans | sales-engineer | `shared/sales-engineer/` |
| Pipeline coverage, forecast accuracy (MAPE), GTM efficiency | revenue-operations | `shared/revenue-operations/` |
| Proposals, contracts, statements of work, DPAs | contract-and-proposal-writer | `shared/contract-and-proposal-writer/` |
| Support SLAs, agent staffing (Erlang C), ticket deflection | support-ops | `shared/support-ops/` |

## Quick start

```bash
# Example: route an account-health request
cat "${CLAUDE_SKILL_DIR}"/shared/customer-success-manager/SKILL.md
python3 "${CLAUDE_SKILL_DIR}"/shared/customer-success-manager/scripts/health_score_calculator.py --help
```

## Rules

- Route to exactly one skill, then follow that skill's workflow. This router ships no tools of its own.
- Use the skills' Python scorers for metrics, not manual estimates; deal/contract outputs are drafts for human legal/commercial review.
