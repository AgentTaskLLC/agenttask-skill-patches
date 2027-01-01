# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/Aperivue/medsci-skills
- Source: https://github.com/Aperivue/medsci-skills/tree/fc74a452884872b0e5fb975b4a4b505304cb39b3/skills/meta-analysis
- Licence: MIT (full text in LICENSE-UPSTREAM, copied from `LICENSE`)
- Date: 2026-12-31

The author does not endorse AgentTask or this copy. Nobody at AgentTask has run this skill or its scripts.

## What changed

- A one-line notice that AgentTask modified the file was added below the front matter of `SKILL.md`.
- Four files from three other skills of the same repository were added under `shared/`, and the paths to them were rewritten.
- The checklist table and two sentences now say that the user supplies the official checklist.

### Files added (4)

Copied from the same repository and commit unless the line says otherwise. A file listed under "Lines changed" was edited after copying.

| File in this copy | Original path |
|---|---|
| `shared/analyze-stats/references/templates/dta_meta_analysis.R` | `skills/analyze-stats/references/templates/dta_meta_analysis.R` |
| `shared/self-review/scripts/check_cohort_arithmetic.py` | `skills/self-review/scripts/check_cohort_arithmetic.py` |
| `shared/sync-submission/scripts/cross_document_n_check.py` | `skills/sync-submission/scripts/cross_document_n_check.py` |
| `shared/sync-submission/scripts/verify_package_integrity.py` | `skills/sync-submission/scripts/verify_package_integrity.py` |

### Lines changed

Line numbers are those of the original file.

`SKILL.md`

- after line 6: the notice line was added
- line 43:

  ````text
  -    results, not an assessment. See `references/checklists/QUADAS3.md`.
  +    results, not an assessment. See the official QUADAS-3 document, which the user supplies.
  ````

- line 281:

  ````text
  - Select the tool by meta-analysis type (see table above), then read its checklist:
  + Select the tool by meta-analysis type (see table above), then read its official checklist, which the user supplies (do not score items from memory):
  ````

- lines 285-291:

  ````text
  - | QUADAS-3 (DTA, current) | `${CLAUDE_SKILL_DIR}/references/checklists/QUADAS3.md` |
  - | QUADAS-2 (DTA, legacy) | `${CLAUDE_SKILL_DIR}/references/checklists/QUADAS2.md` |
  - | RoB 2 (RCT) | `${CLAUDE_SKILL_DIR}/references/checklists/RoB2.md` |
  - | ROBINS-I (NRSI) | `${CLAUDE_SKILL_DIR}/references/checklists/ROBINS_I.md` |
  - | PROBAST (Prediction) | `${CLAUDE_SKILL_DIR}/references/checklists/PROBAST.md` |
  - | NOS (Observational) | `${CLAUDE_SKILL_DIR}/references/checklists/NOS.md` |
  - | JBI (Case Series) | `${CLAUDE_SKILL_DIR}/references/checklists/JBI_Case_Series.md` |
  + | QUADAS-3 (DTA, current) | not in this copy; the user supplies the official document |
  + | QUADAS-2 (DTA, legacy) | not in this copy; the user supplies the official document |
  + | RoB 2 (RCT) | not in this copy; the user supplies the official document |
  + | ROBINS-I (NRSI) | not in this copy; the user supplies the official document |
  + | PROBAST (Prediction) | not in this copy; the user supplies the official document |
  + | NOS (Observational) | not in this copy; the user supplies the official document |
  + | JBI (Case Series) | not in this copy; the user supplies the official document |
  ````

- lines 427-428:

  ````text
  - 1. **Check reporting compliance**: `/check-reporting` with PRISMA-DTA (bundled copy:
  -    `references/checklists/PRISMA_DTA.md`) or PRISMA 2020, then a **second, separate** run over the
  + 1. **Check reporting compliance**: `/check-reporting` with PRISMA-DTA (the user
  +    supplies the official checklist) or PRISMA 2020, then a **second, separate** run over the
  ````

- line 490:

  ````text
  -      `python3 ${CLAUDE_SKILL_DIR}/../sync-submission/scripts/verify_package_integrity.py --record --journal <name>`,
  +      `python3 ${CLAUDE_SKILL_DIR}/shared/sync-submission/scripts/verify_package_integrity.py --record --journal <name>`,
  ````


`references/phase3_screening_detail.md`

- line 213:

  ````text
  -   (`scripts/cross_document_n_check.py --pool-lock`): every numeric claim
  +   (`shared/sync-submission/scripts/cross_document_n_check.py --pool-lock`): every numeric claim
  ````

- line 225:

  ````text
  -   mirror of `/self-review` `check_cohort_arithmetic.py` partition checks).
  +   mirror of `/self-review` `shared/self-review/scripts/check_cohort_arithmetic.py` partition checks).
  ````


`references/phase6_statistical_synthesis.md`

- line 25:

  ````text
  - # bivariate binomial GLMM as primary (analyze-stats dta_meta_analysis.R).
  + # bivariate binomial GLMM as primary (shared/analyze-stats/references/templates/dta_meta_analysis.R).
  ````


`references/r_templates.md`

- line 23:

  ````text
  - # binomial GLMM as primary (analyze-stats dta_meta_analysis.R fits both)
  + # binomial GLMM as primary (shared/analyze-stats/references/templates/dta_meta_analysis.R fits both)
  ````


`references/single_arm_proportion_ma.md`

- line 3:

  ````text
  - Pooling a single proportion (event rate) across single-arm studies — common when randomized comparators are scarce (interventional radiology, surgery, device/technique case series). These conventions prevent the failure modes a methodological reviewer reliably flags. They are distinct from DTA (sensitivity/specificity) pooling; see also `dta_meta_analysis.R`.
  + Pooling a single proportion (event rate) across single-arm studies — common when randomized comparators are scarce (interventional radiology, surgery, device/technique case series). These conventions prevent the failure modes a methodological reviewer reliably flags. They are distinct from DTA (sensitivity/specificity) pooling; see also `shared/analyze-stats/references/templates/dta_meta_analysis.R`.
  ````


`templates/FINAL_POOL_LOCK.yaml.template`

- line 7:

  ````text
  - # `scripts/cross_document_n_check.py --pool-lock` enforces this.
  + # `shared/sync-submission/scripts/cross_document_n_check.py --pool-lock` enforces this.
  ````


`LICENSE-UPSTREAM` and this file were added. Every other file is an unchanged copy.

## What was removed

- `references/checklists/`: `JBI_Case_Series.md`, `NOS.md`, `PRISMA_DTA.md`, `PROBAST.md`, `QUADAS2.md`, `QUADAS3.md`, `ROBINS_I.md`, `RoB2.md`. No open licence was found for them, or only a non-commercial one.
- `references/LICENSES.md`, a table that describes those files only.

## Needs

- Python 3 for the scripts, and R with the packages `mada`, `meta` and `metafor` for the analysis templates.
- `cohort_overlap_check.py` can ask the public PubMed service for article records.
- Steps that name `/make-figures`, `/write-paper`, `/search-lit`, `/check-reporting` or another skill of the author need that skill, which is separate.
