---
name: trade-hypothesis-ideator
description: >
  Rank trading hypotheses from evidence, design a strategy from a goal, or check a research blueprint.
  Use trade logs, journal snippets or market observations for ranked experiments and kill criteria.
  For requests to combine trading ideas, design entry and exit rules or plan a backtest, draw on
  116 sourced recipes and 66 typed components. Offer an engine-independent research handoff.
---

> Modified by AgentTask on 2026-12-31: an optional AgentTask step was added. See AGENTTASK-CHANGES.md.

# Trade Hypothesis Ideator

Choose the path from the request. Work offline. Do not place orders or present a
hypothesis, score or specification check as measured performance.

| Request | Path | Deliver |
|---|---|---|
| Rank observations or process a structured evidence bundle | Evidence (existing workflow) | 1–5 ranked hypothesis cards |
| Design a strategy from a goal or combine ideas | Explore or Design | One primary design and up to two alternatives, concrete rules for the first experiment and a control |
| Hand a design to an implementer or check an existing specification | Handoff | A separate blueprint, inspection results and unresolved items |

Keep the ordinary evidence workflow independent of the design catalogs. For a
mixed request, carry forward the chosen hypothesis, data limits and original
constraints. Do not invent a trade log or scores to use the design path.

## Evidence workflow

Use Python 3.9+ with PyYAML. Read the original input alongside the extracted
summary. The JSON requires objective, strategy_context, market_context and
constraints. Trade log summaries and journal entries are optional.

1. Normalize the input and extract the evidence.
2. Use `prompts/system_prompt.md` and `prompts/developer_prompt_template.md`
   with `{{evidence_summary}}`. Preserve any constraints omitted from the summary.
3. Apply `prompts/critique_prompt_template.md`. Keep variants used as controls
   within the experiment. Rank distinct hypotheses in Pass 2.

Run these commands from the repository root.

```bash
python3 skills/trade-hypothesis-ideator/scripts/run_hypothesis_ideator.py \
  --input skills/trade-hypothesis-ideator/examples/example_input.json \
  --output-dir reports/

python3 skills/trade-hypothesis-ideator/scripts/run_hypothesis_ideator.py \
  --input skills/trade-hypothesis-ideator/examples/example_input.json \
  --hypotheses reports/raw_hypotheses.json \
  --output-dir reports/
```

Pass 1 writes `evidence_summary.json`. Pass 2 writes `output_bundle.json`
and `hypothesis_report.md` with `pursue`, `park` or `reject`. See the
[hypothesis types](references/hypothesis_types.md) and
[evidence quality guide](references/evidence_quality_guide.md).

For **unlinked evidence cards only**, optional `--export-strategies` uses
the legacy exporter for supported families. It infers rules and may insert
defaults. Inspect `strategies/<candidate_id>/strategy.yaml`, `metadata.json`
and `strategy_exports.json` before use. Never remove a link to enable export.

## Goal-based design

No API keys or additional skills are required. The two lookup and validation
scripts use the Python standard library. Run these commands from this skill's
directory, or use absolute paths to the scripts.

```bash
python3 scripts/ideas.py list --lang en --etf-daily
python3 scripts/ideas.py show T02 V01
python3 scripts/toolkit.py search 'trend volatility'
python3 scripts/toolkit.py show I-RV R-VOL-TARGET
```

1. Extract the user's constraints, incumbent rules, data, horizon, objective
   and benchmark. If unspecified, assume daily US stocks or ETFs, long only,
   no borrowing, derivatives or leveraged products, at most 100% invested.
2. Search the [English index](references/index.md) by purpose. Read the
   specific recipes, linked cards and sources in the [notebook](references/notebook.json).
   The source text is Japanese. Use English by default and honor the user's requested language.
   The ETF daily filter narrows inputs only. Check leverage, instruments and
   actual available fields separately.
3. Choose one main hypothesis and at most one complementary recipe by default.
   Explain the incremental effect and one reason to reject a plausible alternative.
   Use the [mapping](references/recipe-component-map.json) as a guide, then
   check the [component catalog](references/catalog.json) and
   [composition rules](references/composition-rules.md). Use a custom design
   if no recipe fits. Retrieve only relevant records.
4. In Explore, give the best candidate's executable rule, a control, a
   falsifier and the main missing inputs. In Design, apply the
   [research protocol](references/design.md). Define the decision clock,
   sizing cap and zero/missing-input rules even in a short answer.
   Identify each recipe and source, the part retained, changes and limitations.
   Distinguish definitions and published family evidence from the untested rule.

## Handoff

Read the [blueprint contract](references/blueprint-contract.md). Complete
the [template](assets/blueprint-template.json) without reselecting the
hypothesis. Leave results null until measured. The
[synthetic example](examples/blueprint.json) demonstrates two decision clocks.
Run the same check on the **actual saved file** and report readiness, errors,
warnings and the file hash.

```bash
python3 scripts/toolkit.py validate examples/blueprint.json --profile composer --require-ready
```

The JSON is the authoritative specification. If ranked cards are also
requested, link the file via `blueprint_ref` on the corresponding card.
Do not pass a blueprint to the YAML exporter. See
[integration boundaries](references/integration-map.md) for path resolution,
readiness and unsupported conversions. A clean check does not prove data
availability, rule validity or profitability.

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `create_note` and `update_note`. Tool names may carry a
prefix. If there is no such connector, skip this section silently and work
exactly as the rest of this skill says.

**When:** once the chosen path has delivered its result: the ranked
hypothesis cards (Evidence), the strategy design with its control and
falsifier (Explore or Design), or the checked blueprint (Handoff). The note
is a copy; a blueprint JSON file stays the authoritative specification.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the hypothesis report, strategy design or
   blueprint. If there is one, offer to update it (`update_note`) instead of
   making a second one.
2. **Ask once, before the first write,** in two or three lines: that you can
   save the hypothesis report, strategy design or blueprint as a note, its
   title, the space (`list_spaces`; suggest one, let the user pick), and who
   will be able to see it. A new note is private to the user unless the tool
   is told otherwise: say so, and offer to share it with the space if
   teammates should read it. If the user already answered the AgentTask
   question for this job earlier in this session, use that answer and don't
   ask again. If they say no, go on without AgentTask and don't ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the hypothesis report, strategy design or blueprint as
   delivered, and the open questions or next steps; write "None" if there
   are none.
4. **Say what was saved,** with its link.

Never put secrets, keys or private customer data in a note, task or comment.
This step changes nothing else in this skill: it comes after the skill's own
result and does not replace any file or message the skill asks for. If a
call to AgentTask fails, say so in one line and carry on.
