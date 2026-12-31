# AgentTask changes

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/anthropics/knowledge-work-plugins
- Source: https://github.com/anthropics/knowledge-work-plugins/tree/cda82fc853026cda5cfac488ea6d931cf5c89859/pdf-viewer/skills/view-pdf
- Revision copied: cda82fc85302
- Author: Anthropic (anthropics/knowledge-work-plugins)
- Licence: Apache-2.0 (upstream text in LICENSE-UPSTREAM)
- Date of changes: 2026-12-31

## What changed

- SKILL.md: added the one-line AgentTask notice under the front matter.
- reference/pdf-server.mcp.json: the server entry copied from the same plugin (pdf-viewer/.mcp.json). Reason: the original folder did not include it, so none of its tools could start.
- SKILL.md: added "Before you start", which checks for the tools, asks before installing, and says what to do without the viewer. The facts come from the plugin's own README.
- SKILL.md: "You have access to a local PDF server" now reads "This skill uses a local PDF server".
- LICENSE-UPSTREAM: the repository's licence file, copied unchanged.

## Files edited

- SKILL.md

## Files copied in from elsewhere in the same repository, or added

- reference/pdf-server.mcp.json

## What this copy can no longer do

- Nothing the original did is lost.
