# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/Aperivue/medsci-skills
- Source: https://github.com/Aperivue/medsci-skills/tree/fc74a452884872b0e5fb975b4a4b505304cb39b3/skills/check-reporting
- Licence: MIT; checklists CC BY or CC0 (full text in LICENSE-UPSTREAM, copied from `LICENSE`)
- Date: 2026-12-31

The author does not endorse AgentTask or this copy. Nobody at AgentTask has run this skill or its scripts.

## What changed

- A one-line notice that AgentTask modified the file was added below the front matter of `SKILL.md`.
- The list of checklist files, one table row, the description and the sentences about a missing checklist were adjusted.
- `THIRD-PARTY-NOTICES-UPSTREAM.md` is the author's `THIRD-PARTY-NOTICES.md`, unchanged. It and `references/LICENSES.md` also name files that are not in this copy.
- The 20 checklists that remain are under CC BY 4.0, CC BY or CC0, as the header of each file says. They keep their credits.

### Files added (1)

Copied from the same repository and commit unless the line says otherwise. A file listed under "Lines changed" was edited after copying.

| File in this copy | Original path |
|---|---|
| `THIRD-PARTY-NOTICES-UPSTREAM.md` | `THIRD-PARTY-NOTICES.md` |

### Lines changed

Line numbers are those of the original file.

`SKILL.md`

- line 3:

  ````text
  - description: Use when auditing a manuscript item by item against a reporting guideline or risk-of-bias tool. Covers 49 reporting guidelines and risk-of-bias tools (STROBE, CONSORT, STARD, TRIPOD+AI, PRISMA, QUADAS and more), marking each item PRESENT, PARTIAL or MISSING. Not a reviewer critique (/self-review).
  + description: Use when auditing a manuscript item by item against a reporting guideline or risk-of-bias tool. Holds 20 openly licensed checklists (STROBE, CONSORT, STARD, TRIPOD+AI, PRISMA and more) and uses the official file you supply for the others, marking each item PRESENT, PARTIAL or MISSING. Not a reviewer critique (/self-review).
  ````

- after line 7: the notice line was added
- line 11:

  ````text
  + 
  + This copy holds only the 20 checklists with an open licence. For any other instrument this
  + skill names (for example CARE, CLAIM 2024, PRISMA-DTA, QUADAS-3, RoB 2, TRIPOD-LLM), ask the user
  + for the official checklist file and read that. Never build its items from memory.
  ````

- line 17:

  ````text
  - - `STROBE_MR.md` -- STROBE-MR 2021
  ````

- line 20:

  ````text
  - - `TARGET.md` -- TARGET 2025
  ````

- lines 23-25:

  ````text
  - - `CROSS.md` -- CROSS 2021 + CHERRIES (internet surveys)
  - - `SRQR.md` -- SRQR 2014 (all qualitative approaches)
  - - `COREQ.md` -- COREQ 2007 (interviews and focus groups)
  ````

- line 28:

  ````text
  - - `TRIPOD.md` -- TRIPOD 2015
  ````

- lines 30-31:

  ````text
  - - `TRIPOD_LLM.md` -- TRIPOD-LLM 2025
  - - `PGS_RS.md` -- PGS-RS / PRS-RS 2021
  ````

- lines 36-38:

  ````text
  - - `CLAIM_2024.md` -- CLAIM 2024
  - - `DECIDE_AI.md` -- DECIDE-AI 2022
  - - `MI_CLEAR_LLM.md` -- MI-CLEAR-LLM
  ````

- lines 41-43:

  ````text
  - - `CARE.md` -- CARE 2013
  - - `SQUIRE_2.md` -- SQUIRE 2.0
  - - `GRRAS.md` -- GRRAS
  ````

- lines 46-49:

  ````text
  - - `PRISMA_DTA.md` -- PRISMA-DTA
  - - `PRISMA_P.md` -- PRISMA-P
  - - `PRISMA_ScR.md` -- PRISMA-ScR
  - - `MOOSE.md` -- MOOSE
  ````

- lines 51-57:

  ````text
  - - `AMSTAR2.md` -- AMSTAR 2
  - - `QUADAS3.md` -- QUADAS-3
  - - `QUADAS2.md` -- QUADAS-2
  - - `QUADAS_C.md` -- QUADAS-C
  - - `RoB2.md` -- RoB 2
  - - `ROBINS_I.md` -- ROBINS-I
  - - `ROBINS_E.md` -- ROBINS-E
  ````

- line 59:

  ````text
  - - `ROB_ME.md` -- ROB-ME
  ````

- lines 61-63:

  ````text
  - - `PROBAST.md` -- PROBAST
  - - `PROBAST_AI.md` -- PROBAST+AI
  - - `NOS.md` -- NOS
  ````

- line 117:

  ````text
  - | Risk of bias (comparative DTA studies) | QUADAS-C | **QUADAS-3** (use both; apply the E&E's adaptation — see *Using QUADAS-C with QUADAS-3* in `QUADAS3.md`) |
  + | Risk of bias (comparative DTA studies) | QUADAS-C | **QUADAS-3** (use both; apply the E&E's adaptation — see *Using QUADAS-C with QUADAS-3* in the official QUADAS documents) |
  ````

- line 180:

  ````text
  -      user, and stop unless they explicitly opt in (next bullet).
  +      user, and stop unless they supply the official checklist file or explicitly opt in (next bullet).
  ````


`LICENSE-UPSTREAM` and this file were added. Every other file is an unchanged copy.

## What was removed

- 29 files in `references/checklists/`: `AMSTAR2.md`, `CARE.md`, `CLAIM_2024.md`, `COREQ.md`, `CROSS.md`, `DECIDE_AI.md`, `GRRAS.md`, `MI_CLEAR_LLM.md`, `MOOSE.md`, `NOS.md`, `PGS_RS.md`, `PRISMA_DTA.md`, `PRISMA_P.md`, `PRISMA_ScR.md`, `PROBAST.md`, `PROBAST_AI.md`, `QUADAS2.md`, `QUADAS3.md`, `QUADAS_C.md`, `ROBINS_E.md`, `ROBINS_I.md`, `ROB_ME.md`, `RoB2.md`, `SQUIRE_2.md`, `SRQR.md`, `STROBE_MR.md`, `TARGET.md`, `TRIPOD.md`, `TRIPOD_LLM.md`. Their header or the author's licence table says non-commercial, no open licence, or not resolved.

## Needs

- Python 3 for the check scripts.
- `tests/checklist_sources/refresh_from_europepmc.py` is a maintainer script that downloads from Europe PMC; the skill does not call it. Some of the author's tests expect the removed files.
