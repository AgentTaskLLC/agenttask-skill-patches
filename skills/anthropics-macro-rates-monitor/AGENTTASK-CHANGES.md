# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/anthropics/financial-services
- Source: https://github.com/anthropics/financial-services/tree/18162e3e891fc005e5e44523e392e73a1a202da8/plugins/partner-built/lseg/skills/macro-rates-monitor
- Licence: Apache-2.0 (see LICENSE-UPSTREAM)
- Date: 2026-12-31

## What was changed

- `SKILL.md`, "Available MCP Tools": the list of five LSEG data tools was removed, because they need a paid LSEG account. A "Data Inputs" section says what to upload or look up instead.
- `SKILL.md`, "Tool Chaining Workflow": the same six steps are kept, with the tool calls taken out. The formulas are unchanged.
- `SKILL.md`, "Macro Search Patterns": the vendor series-code wildcards were removed. The advice on seasonal adjustment and frequency is kept.
- `SKILL.md`, introduction: "from MCP tools" now names the user's files or public sources.
- `SKILL.md`: one line added at the top to say this copy is modified.
- `LICENSE-UPSTREAM` and `AGENTTASK-CHANGES.md`: added.

## What this copy can no longer do

- Pull LSEG macro series, curves, breakevens, swap prices or price history by itself.
- Fill the swap spread table unless the user supplies swap rates.

## AgentTask step (added 2026-12-31)

One section, "AgentTask (optional)", was added to `SKILL.md`, after "Output Format". With an AgentTask connector in the session, it offers to save the macro and rates dashboard as a note, after a search for an existing note and one question to the user. Without a connector the section is skipped. Nothing else was changed or removed for this.
