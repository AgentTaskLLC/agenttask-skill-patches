# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/leofankm/claude-seo-skill
- Source: https://github.com/leofankm/claude-seo-skill/tree/6b3facfe5c049fe7deb0d2b4d950482783252e75/skills/seo-audit
- Licence: MIT (full text in LICENSE-UPSTREAM, copied from `LICENSE`)
- Date: 2026-12-31

The author does not endorse AgentTask or this copy. Nobody at AgentTask has run this skill or its scripts.

## What changed

- A one-line notice that AgentTask modified the file was added below the front matter of `SKILL.md`.
- The two scripts, six helper instructions, the overview skill and its reference files were added under `shared/`.
- File paths in the text were rewritten to those places.
- A note to ask the user first was added to the line that runs Lighthouse through npm.

### Files added (18)

Copied from the same repository and commit unless the line says otherwise. A file listed under "Lines changed" was edited after copying.

| File in this copy | Original path |
|---|---|
| `shared/agents/seo-content.md` | `agents/seo-content.md` |
| `shared/agents/seo-performance.md` | `agents/seo-performance.md` |
| `shared/agents/seo-schema.md` | `agents/seo-schema.md` |
| `shared/agents/seo-sitemap.md` | `agents/seo-sitemap.md` |
| `shared/agents/seo-technical.md` | `agents/seo-technical.md` |
| `shared/agents/seo-visual.md` | `agents/seo-visual.md` |
| `shared/skills/seo/SKILL.md` | `skills/seo/SKILL.md` |
| `shared/skills/seo/references/agent-user-agents.md` | `skills/seo/references/agent-user-agents.md` |
| `shared/skills/seo/references/backlink-metrics.md` | `skills/seo/references/backlink-metrics.md` |
| `shared/skills/seo/references/cwv-thresholds.md` | `skills/seo/references/cwv-thresholds.md` |
| `shared/skills/seo/references/eeat-framework.md` | `skills/seo/references/eeat-framework.md` |
| `shared/skills/seo/references/keyword-difficulty.md` | `skills/seo/references/keyword-difficulty.md` |
| `shared/skills/seo/references/mcp-quality.md` | `skills/seo/references/mcp-quality.md` |
| `shared/skills/seo/references/openapi-compliance.md` | `skills/seo/references/openapi-compliance.md` |
| `shared/skills/seo/references/quality-gates.md` | `skills/seo/references/quality-gates.md` |
| `shared/skills/seo/references/schema-types.md` | `skills/seo/references/schema-types.md` |
| `shared/skills/seo/scripts/capture_screenshot.py` | `skills/seo/scripts/capture_screenshot.py` |
| `shared/skills/seo/scripts/fetch_page.py` | `skills/seo/scripts/fetch_page.py` |

### Lines changed

Line numbers are those of the original file.

`SKILL.md`

- after line 9: the notice line was added
- lines 14-15:

  ````text
  - 1. **Fetch homepage** — use `scripts/fetch_page.py` to retrieve HTML
  - 2. **Detect business type** — analyze homepage signals per seo orchestrator
  + 1. **Fetch homepage** — use `shared/skills/seo/scripts/fetch_page.py` to retrieve HTML
  + 2. **Detect business type** — analyze homepage signals per the "Industry Detection" section of `shared/skills/seo/SKILL.md`
  ````


`shared/agents/seo-performance.md`

- line 60:

  ````text
  - **LCP subparts** (TTFB, resource load delay, resource load time, element render delay) are now available in CrUX data (February 2025). See `seo/references/cwv-thresholds.md` for details.
  + **LCP subparts** (TTFB, resource load delay, resource load time, element render delay) are now available in CrUX data (February 2025). See `shared/skills/seo/references/cwv-thresholds.md` for details.
  ````

- line 68:

  ````text
  - # Lighthouse CLI
  + # Lighthouse CLI (downloads and runs an npm package: ask the user first)
  ````


`shared/agents/seo-schema.md`

- line 54:

  ````text
  - For video schema types (VideoObject, BroadcastEvent, Clip, SeekToAction), see `schema/templates.json`.
  + For video schema types (VideoObject, BroadcastEvent, Clip, SeekToAction), see schema.org (the author's repository has no `schema/templates.json`).
  ````


`shared/agents/seo-visual.md`

- line 45:

  ````text
  - Use `scripts/capture_screenshot.py` for browser automation:
  + Use `shared/skills/seo/scripts/capture_screenshot.py` for browser automation:
  ````


`LICENSE-UPSTREAM` and this file were added. Every other file is an unchanged copy.

## What was removed

Nothing was removed.

## Needs

- Python with `requests`, and `playwright` with Chromium for screenshots. The user installs these.
- The scripts open the web pages you name.
- Parts of this repository resemble AgriciDaniel/claude-seo, which is also under the MIT licence.
